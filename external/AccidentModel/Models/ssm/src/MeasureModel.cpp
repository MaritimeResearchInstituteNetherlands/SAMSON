// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <ssm/MeasureModel.h>

namespace ssm
{
bool MeasureModel::loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames)
{
	loadTable(path, filenames, "pilotassistanceShip", m_pilotAssistanceShipDataBase);
	loadTable(path, filenames, "pilotassistanceZones", m_pilotAssistanceZonesDataBase);
	loadTable(path, filenames, "ertvOperationData", m_ertvOperationDataBase);
	loadTable(path, filenames, "ertvConnectionTables", m_ertvConnectionsDataBase);
	loadTable(path, filenames, "ertvObjectBlacklist", m_ertvObjectBlacklistDataBase);

	indexTable(m_pilotAssistanceShipDataBase, m_pilotAssistanceShip);
	indexTable(m_pilotAssistanceZonesDataBase, m_pilotAssistanceZones);
	indexTable(m_ertvOperationDataBase, m_ertvOperationData);

	// Create and sort the tables
	for (const auto& entry : m_ertvConnectionsDataBase) {
		m_ertvConnectionTables[entry->getTableUid()].push_back(entry);
	}
	for (auto& table : m_ertvConnectionTables) {
		std::sort(table.second.begin(), table.second.end(), [](sio::datamodel::Data<ErtvConnectionTablesScheme> a, sio::datamodel::Data<ErtvConnectionTablesScheme> b) { return b->getScale() > a->getScale(); });
	}

	return validate();
}



void MeasureModel::help()
{
	std::string header;
	std::ofstream dummy;
	boost::archive::csv_oarchive oa(dummy);

	LogInfo("Samson Standard Model (SSM) MeasureModel contains the following tables:");
	header = oa.generateHeader(PilotAssistanceShipScheme());
	LogInfo("\t pilotassistanceShip:");
	LogInfo("\t\t " << header);
	header = oa.generateHeader(PilotAssistanceZoneScheme());
	LogInfo("\t pilotassistanceZone:");
	LogInfo("\t\t " << header);
	LogInfo("\t ertvOperationData:");
	header = oa.generateHeader(ErtvOperationDataScheme());
	LogInfo("\t\t " << header);
	LogInfo("\t ertvConnectionTables:")
	header = oa.generateHeader(ErtvConnectionTablesScheme());
	LogInfo("\t\t " << header);
	LogInfo("\t ertvObjectBlackilist:");
	header = oa.generateHeader(ErtvObjectBlacklistScheme());
	LogInfo("\t\t " << header);
}



bool MeasureModel::validate()
{
	// Operations
	for (size_t i = 0; i < m_ertvOperationData.size(); i++) {
		const auto& operationData = m_ertvOperationData.get(i);
		std::string connectionTableUid = operationData->getConnectionTableUid();
		if (m_ertvConnectionTables.find(connectionTableUid) == m_ertvConnectionTables.end()) {
			LogError("Ertv operation scheme with uid " << operationData->getUID() << " has an unknown connectionTable uid of " << connectionTableUid << ".");
		}

		if (operationData->getLowestScale() < 0) {
			LogError("Invalid value for highest_scale: " << operationData->getLowestScale() << " must be equal or larger than 0.");
		}
		if (operationData->getHighestScale() > 12) {
			LogError("Invalid value for highest_scale: " << operationData->getHighestScale() << " must be equal or lower than 12.");
		}
		if (operationData->getLowestScale() > operationData->getHighestScale()) {
			LogError("Invalid value for lowest_scale, lowest_scale should be smaller that highest_scale.")
		}
	}

	// Connections
	bool valid = true;
	for (const auto& table : m_ertvConnectionTables) {
		int scale = 0;
		if (table.second.size() < 13) {
			LogError("connection table " << table.first << " is not defined for all scales.");
		}
		for (const auto& data : table.second) {
			if (scale > 12) {
				LogError("To many scales in ertv connection table " << table.first);
				valid = false;
			}
			if (data->getScale() != scale) {
				LogError("Missing scale " << scale << " in table " << table.first);
				valid = false;
			}
			if (data->getProbability() < 0.0 || data->getProbability() > 1.0) {
				LogError("Incorrect probability found in Ertv Connection table entry " << data->getUID() << ". Should be in the range of [0,1]");
			}
			scale++;
		}
	}

	return valid;
}
} // namespace ssm
