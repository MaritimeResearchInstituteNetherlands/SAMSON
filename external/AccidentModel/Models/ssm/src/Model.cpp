// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <ssm/Model.h>
#include <ssm/ModelTypes.h>
#include <ssm/ModelCoefficients.h>
#include <sml/GeoUtils.h>
#include <sml/Polygon.h>
#include <tdb/TrafficDataBase.h>

namespace ssm
{
SamsonStandardModel::SamsonStandardModel(std::string accuracyLevel)
	: m_useEngineRepair(true)
	, m_useAnchoring(true)
	, m_usePassingDistance(false)
	, m_useAvoidance(true)
	, m_accuracyLevel(accuracyLevel)
{
}



bool SamsonStandardModel::loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames)
{
	// Set up general weather data based on wind force
	LogInfo("Creating samson exposure model");
	ModelCoefficients::get().setCoefficients(m_accuracyLevel);

	// Load submodels
	bool valid = true;
	if (!m_exposureModel.loadModel(path, filenames)) valid = false;
	if (!m_causationModel.loadModel(path, filenames)) valid = false;
	if (!m_measureModel.loadModel(path, filenames)) valid = false;

	// Load config

	if (!filenames.contains("measuresConfig")) {
		LogWarning("Filename for measuresConfig not found.")
		valid = false;
	}
	else {
		std::string filename = std::string(path) + std::string(filenames["measuresConfig"][0]);
		try {
			m_measureConfig = YAML::LoadFile(filename);
		}
		catch (...) {
			LogError("An error occured while tring to read measureConfig. Filename may be incorrect: " << filename)
		}
		auto apiNode = m_measureConfig["apiVersion"];
		if (!apiNode) {
			LogWarning("The property apiVersion of " << filename << " could not be found.");
		}
		std::string inputApiVersion = apiNode.as<std::string>();
		if (!((inputApiVersion.compare("0.0.1")) == 0)) {
			LogError("Expecting an apiVersion of 0.0.1");
		}
	}

	return valid;
}



void SamsonStandardModel::help()
{
	ExposureModel exposureModel;
	CausationModel causationModel;
	MeasureModel measureModel;

	exposureModel.help();
	causationModel.help();
	measureModel.help();
}



void SamsonStandardModel::loadErtvs(const tdb::AreaModel& areaModel)
{
	LogInfo("Loading ertvs.");
	const auto& vertices(areaModel.getVertices());
	const auto& operationData(m_measureModel.getErtvOperationData());
	const auto& connectionTables(m_measureModel.getErtvConnectionTables());
	size_t numErtv = areaModel.getErtvs().size();
	m_ertvs.resize(numErtv);
	for (size_t i = 0; i < numErtv; i++) {
		auto& ertv = m_ertvs[i];
		const auto& scheme = areaModel.getErtvs().get(i);
		const auto& vertexScheme = vertices.get(scheme->getVertexUID());
		const auto& operation = operationData.get(scheme->getOperationDataUid());
		std::string connectionUid = operation->getConnectionTableUid();
		const auto& connectionTable = (*connectionTables.find(connectionUid)).second;
		double baseVelocity = scheme->getSpeed();

		ertv.dispatchTime = operation->getDispatchTime();
		ertv.location = { vertexScheme->getLatitude(), vertexScheme->getLongitude() };
		for (size_t scale = 0; scale < 13; scale++) {
			ertv.velocity[scale] = baseVelocity * (scale < 5 ? 1.0 : -0.01171875 * (double(scale) - 4.0) * (double(scale) - 4.0) + 1);
			bool available = scale >= operation->getLowestScale() && scale <= operation->getHighestScale();
			ertv.available[scale] = available ? true : false;
			ertv.failure[scale] = (1.0 - connectionTable[scale]->getProbability());
		}
	}
}



void SamsonStandardModel::setup(const tdb::AreaModel& areaModel, const tdb::TrafficModel& trafficModel)
{
	readMeasureConfig();

	LogInfo("Computing drift models.");
	size_t numWeatherstations = areaModel.getWeatherstations().size();
	size_t numShipCategories = trafficModel.getShipCategories().size();

	m_driftModels.resize(numWeatherstations);
	for (size_t i = 0; i < numWeatherstations; i++) {
		// Set up a generic drift model for this weather station
		const auto& ws = areaModel.getWeatherstations().get(i);
		DriftModelGenerator driftModelGenerator(areaModel, *ws, m_useEngineRepair, m_useAnchoring, m_useErtv);

		// Compute the ship-specific drift model
		m_driftModels[i].resize(numShipCategories);
		for (size_t j = 0; j < numShipCategories; j++) {
			const auto& sc = trafficModel.getShipCategories().get(j);
			driftModelGenerator.compute(m_driftModels[i][j], sc->getUID(), sc->getDraft(), sc->getHeight());
		}

		// Create drift angle discretisation
		DriftModel driftAngleModel;
		driftModelGenerator.compute(driftAngleModel, "", 0.01, 0.01);
		m_driftDiscretisation[ws->getUID()] = driftAngleModel.getDiscretisation();
	}


	loadErtvs(areaModel);
}



const size_t SamsonStandardModel::getShipLinkDataIndex(const sim::ShipLinkData::UidType& uid) const
{
	return m_exposureModel.getIndexedShipLinkData().getIndex(uid);
}



const size_t SamsonStandardModel::getShipCellDataIndex(const sim::ShipCellData::UidType& uid) const
{
	return m_exposureModel.getIndexedShipCellData().getIndex(uid);
}



std::unique_ptr<sim::Link> SamsonStandardModel::createLink(const size_t& linkIndex, const sio::datamodel::Data<tdb::LinkScheme>& linkScheme, const tdb::TrafficDataBase& trafficDataBase) const
{
	return std::make_unique<ssm::Link>(linkIndex, linkScheme, *this, trafficDataBase);
}
	


std::unique_ptr<sim::Cell> SamsonStandardModel::createCell(const size_t& cellIndex, const sio::datamodel::Data<tdb::CellScheme>& cellScheme, const tdb::TrafficDataBase& trafficDataBase) const
{
	return std::make_unique<ssm::Cell>(cellIndex, cellScheme, *this, trafficDataBase);
}
	


std::unique_ptr<sim::Object> SamsonStandardModel::createObject(const size_t& objectIndex, const sio::datamodel::Data<tdb::ObjectScheme>& objectScheme, const std::vector<sml::Coordinate2D>& coordinates) const
{
	const auto& data = m_measureModel.getErtvObjectBlacklistDataBase();
	bool ertvObject = true;
	for (const auto& entry : data) {
		if (entry->getObjectUid() == objectScheme->getUID()) {
			ertvObject = false;
		}
	}
	return std::make_unique<ssm::Object>(objectIndex, objectScheme, coordinates, ertvObject);
}



std::unique_ptr<sim::LinkLink> SamsonStandardModel::createLinkLink(const sim::Link& linkA, const sim::Link& linkB, const tdb::TrafficDataBase& trafficDataBase) const
{
	return std::make_unique<ssm::LinkLink>(linkA, linkB, *this, trafficDataBase);
}



std::unique_ptr<sim::LinkCell> SamsonStandardModel::createLinkCell(const sim::Link& link, const sim::Cell& cell, const tdb::TrafficDataBase& trafficDatabase) const
{
	return std::make_unique<ssm::LinkCell>(link, cell, *this, trafficDatabase);
}



std::unique_ptr<sim::LinkObject> SamsonStandardModel::createLinkObject(const sim::Link& link, const tdb::TrafficDataBase& trafficDataBase, const tdb::WeatherstationScheme& wss) const
{
	return std::make_unique<ssm::LinkObject>(link, *this, trafficDataBase, wss);
}



std::unique_ptr<sim::CellObject> SamsonStandardModel::createCellObject(const sim::Cell& cell, const tdb::TrafficDataBase& trafficDataBase, const tdb::WeatherstationScheme& wss) const
{
	return std::make_unique<ssm::CellObject>(cell, *this, trafficDataBase, wss);
}



// Conditions for a LinkLink are
// 1) When the endpoint of the links share the same way point, a LinkLink interaction is present (crossing,...)
// 2) When two opposite links share the same way points (head-on)
bool SamsonStandardModel::isLinkLinkPair(const sim::Link& linkA, const sim::Link& linkB) const
{
	const auto& wpAStart = linkA.getLinkScheme()->getStart();
	const auto& wpAEnd = linkA.getLinkScheme()->getEnd();
	const auto& wpBStart = linkB.getLinkScheme()->getStart();
	const auto& wpBEnd = linkB.getLinkScheme()->getEnd();
	if (wpAEnd == wpBEnd) {
		LogVerbose("Found crossing links " << linkA.getUID() << " and " << linkB.getUID());
		return true;
	}
		
	if (wpAEnd == wpBStart && wpBEnd == wpAStart) {
		LogVerbose("Found head-on links " << linkA.getUID() << " and " << linkB.getUID());
		return true;
	}

	return false;
}



bool SamsonStandardModel::isLinkCellPair(const sim::Link& link, const sim::Cell& cell) const
{
	// Create link polygon in the cell coordinates
	sml::Polygon p;
	const std::vector<sml::Coordinate2D> rectangle = link.getRectangle();
	for (size_t i = 0; i < rectangle.size() - 1; i++) { // Convert from polyline to polygon we dont need the last vertex
		p.addVertex(sml::GeoUtils::projectToPlane(cell.getOrigin(), rectangle[i]));
	}

	// Check if a vertex is inside the polygon
	std::vector<sml::Polygon> intersections = p.getIntersectionWith(cell.getPolygon());
	if (intersections.size() > 0) {
		return true;
	}

	return false;
}



bool SamsonStandardModel::isLinkObjectPair(const size_t& linkIndex, const size_t& objectIndex) const
{
	return true;
}



bool SamsonStandardModel::isCellObjectPair(const size_t& cellIndex, const size_t& objectIndex) const
{
	return true;
}



const std::vector<DriftModel>& SamsonStandardModel::getDriftModels(const tdb::WeatherstationScheme& weatherStationScheme) const
{
	for (const auto& entry : m_driftModels) {
		if (entry[0].getWeatherStationUID() == weatherStationScheme.getUID()) {
			return entry;
		}
	}

	LogError("Unexpected error has occurred while finding drift models for weather station " << weatherStationScheme.getUID());
	return m_driftModels[0];
}



const std::vector<double>& SamsonStandardModel::getDriftDiscretisation(const tdb::WeatherstationScheme& weatherStationScheme) const
{
	for (const auto& entry : m_driftDiscretisation) {
		if (entry.first == weatherStationScheme.getUID()) {
			return entry.second;
		}
	}
	LogError("Unexpected error has occurred while finding drift models for weather station " << weatherStationScheme.getUID());
	return m_driftDiscretisation.begin()->second;
}



void SamsonStandardModel::readMeasureConfig()
{
	LogInfo("Loading measures configuration");
	if (YAML::Node node = m_measureConfig["driftMeasures"]) {
		std::string engineRepair = "engineRepair";
		if (auto parameter = node[engineRepair]) {
			m_useEngineRepair = parameter.as<bool>();
		}
		std::string anchoring = "anchoring";
		if (auto parameter = node[anchoring]) {
			m_useAnchoring = parameter.as<bool>();
		}
		std::string passingDistance = "passingDistance";
		if (auto parameter = node[passingDistance]) {
			m_usePassingDistance = parameter.as<bool>();
		}
		std::string ertv = "ertv";
		if (auto parameter = node[ertv]) {
			m_useErtv = parameter.as<bool>();
		}
		LogInfo("\tDrift measures configuration:");
		LogInfo("\t\t" << engineRepair <<": " << std::boolalpha << m_useEngineRepair);
		LogInfo("\t\t" << anchoring <<": " << std::boolalpha << m_useAnchoring);
		LogInfo("\t\t" << passingDistance << ": " << std::boolalpha << m_usePassingDistance);
		LogInfo("\t\t" << ertv << ": " << std::boolalpha << m_useErtv);
	}
	else {
		LogInfo("driftMeasures node in measuresConfig is not present.")
	}
	if (YAML::Node node = m_measureConfig["ramMeasures"]) {
		std::string avoidance = "avoidance";
		if (auto parameter = node[avoidance]) {
			m_useAvoidance = parameter.as<bool>();
		}
		LogInfo("\tRam measures configuration:");
		LogInfo("\t\t" << avoidance << ": " << std::boolalpha << m_useAvoidance);
	}
	else {
		LogInfo("ramMeasures node in measuresConfig is not present.")
	}
}



double getShipSpeed(double u, const tdb::ShipCategoryScheme& shipCatData)
{
	if (std::isnan(u)) {
		u = shipCatData.getDefaultSpeed();
	}
	return u;
}



CollisionData computeCollisionData(const double cosAngle, const double sinAngle, const double u_i, const double u_j, const tdb::ShipCategoryScheme& shipCatData_i, const tdb::ShipCategoryScheme& shipCatData_j)
{
	CollisionData collisionData;

	// Relative collision speed
	collisionData.u_ij = std::sqrt(u_i * u_i + u_j * u_j - 2.0 * u_i * u_j * cosAngle);
	if (collisionData.u_ij != 0.0) {

		// Compute the collision length
		const double factor_i = u_i * sinAngle / collisionData.u_ij;
		const double factor_j = u_j * sinAngle / collisionData.u_ij;
		const double li = shipCatData_i.getLength() * factor_j;
		const double lj = shipCatData_j.getLength() * factor_i;
		const double bi = shipCatData_i.getWidth() * std::sqrt(1.0 - factor_j * factor_j);
		const double bj = shipCatData_j.getWidth() * std::sqrt(1.0 - factor_i * factor_i);
		collisionData.d_ij = li + lj + bi + bj;

		// Compute the length where i hits j
		double d_itoj = lj;
		if (cosAngle > 0.0) {
			// Overtaking-like case (e.g. ships face same direction)
			if (u_j * cosAngle - u_i < 0.0) {
				d_itoj += bi;
			}
			if (u_j - cosAngle * u_i < 0.0) {
				d_itoj += bj;
			}
		}
		else {
			// head-on-like case (e.g. ships face opposite direction)
			d_itoj += 0.5 * (bi + bj);
		}
		collisionData.p_itoj = d_itoj / collisionData.d_ij;

		//std::cout << "u_ij=" << collisionData.u_ij << ", d_ij=" << collisionData.d_ij << ", p_itoj=" << collisionData.p_itoj << std::endl;

	}
	return collisionData;
}

} // namespace ssm

