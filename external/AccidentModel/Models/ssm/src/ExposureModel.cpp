// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include <ssm/ExposureModel.h>

namespace ssm
{
bool ExposureModel::loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames)
{
	loadTable(path, filenames, "shipLinkData", m_shipLinkDataBase);
	loadTable(path, filenames, "shipCellData", m_shipCellDataBase);

	// Setup indexed table
	indexTable(m_shipLinkDataBase, m_shipLinkData);
	indexTable(m_shipCellDataBase, m_shipCellData);


	return validate();
}



bool ExposureModel::validate()
{
	return true;
}



void ExposureModel::help()
{
	std::string header;
	std::ofstream dummy;
	boost::archive::csv_oarchive oa(dummy);

	LogInfo("Samson Standard Model (SSM) ExposureModel contains the following tables:");
	header = oa.generateHeader(ShipLinkDataScheme());
	LogInfo("\t shipLinkData:");
	LogInfo("\t\t " << header);
	header = oa.generateHeader(ShipCellDataScheme());
	LogInfo("\t shipCelldata:");
	LogInfo("\t\t " << header);
}

} // namespace ssm


