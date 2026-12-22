// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include <sio/datamodel/Model.h>
#include <ssm/MeasureSchemes.h>

namespace ssm
{
	using IndexedErtvOperationData = sio::datamodel::IndexedDataTable<ErtvOperationDataScheme, std::string>;
	using IndexedPilotAssistanceShip = sio::datamodel::IndexedDataTable<PilotAssistanceShipScheme, std::string>;
	using IndexedPilotAssistanceZones = sio::datamodel::IndexedDataTable<PilotAssistanceZoneScheme, std::string>;
	using IndexedErtvConnectionTables = std::unordered_map<std::string, sio::datamodel::DataTable<ErtvConnectionTablesScheme>>;

	class MeasureModel : public sio::datamodel::Model
	{
	public:

		MeasureModel() {}

		bool loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames) final;

		void help() final;

		bool validate();

		inline const IndexedPilotAssistanceShip& getPilotAssistanceShip() const { return m_pilotAssistanceShip; }

		inline const IndexedPilotAssistanceZones& getPilotAssistanceZones() const { return m_pilotAssistanceZones; }

		inline const IndexedErtvOperationData getErtvOperationData() const { return m_ertvOperationData; }

		inline const IndexedErtvConnectionTables getErtvConnectionTables() const { return m_ertvConnectionTables; }

		inline const sio::datamodel::DataTable<ErtvObjectBlacklistScheme>& getErtvObjectBlacklistDataBase() const { return m_ertvObjectBlacklistDataBase; }

	private:
		// Measure database
		sio::datamodel::DataTable<PilotAssistanceShipScheme> m_pilotAssistanceShipDataBase;
		sio::datamodel::DataTable<PilotAssistanceZoneScheme> m_pilotAssistanceZonesDataBase;
		sio::datamodel::DataTable<ErtvOperationDataScheme> m_ertvOperationDataBase;
		sio::datamodel::DataTable<ErtvConnectionTablesScheme> m_ertvConnectionsDataBase;
		sio::datamodel::DataTable<ErtvObjectBlacklistScheme> m_ertvObjectBlacklistDataBase;

		// Indexed
		IndexedPilotAssistanceShip m_pilotAssistanceShip;
		IndexedPilotAssistanceZones m_pilotAssistanceZones;
		IndexedErtvOperationData m_ertvOperationData;
		IndexedErtvConnectionTables m_ertvConnectionTables;
	};
} // namespace ssm

