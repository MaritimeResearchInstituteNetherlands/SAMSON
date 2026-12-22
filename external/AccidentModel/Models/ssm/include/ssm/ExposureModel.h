// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include "ssm_export.h"
#include <sio/datamodel/Model.h>
#include <sml/AngleBounds.h>
#include <ssm/ExposureSchemes.h>
#include <numbers>

namespace ssm
{

class ExposureModel : public sio::datamodel::Model
{
public:
	using IndexedShipLinkData = sio::datamodel::IndexedDataTable<ssm::ShipLinkDataScheme, ssm::ShipLinkDataScheme::UidType>;
	using IndexedShipCellData = sio::datamodel::IndexedDataTable<ssm::ShipCellDataScheme, ssm::ShipCellDataScheme::UidType>;

	ExposureModel() {}

	bool loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames) final;

	bool validate();

	void help() final;

	inline const auto& getIndexedShipLinkData() const { return m_shipLinkData; }

	inline const auto& getIndexedShipCellData() const { return m_shipCellData; }

private:
	sio::datamodel::DataTable<ShipLinkDataScheme> m_shipLinkDataBase;
	sio::datamodel::DataTable<ShipCellDataScheme> m_shipCellDataBase;

	// Indexed tables for fast reference
	IndexedShipLinkData m_shipLinkData;
	IndexedShipCellData m_shipCellData;
};

} // namespace ssm


