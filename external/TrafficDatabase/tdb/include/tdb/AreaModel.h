// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once
#include "tdb_export.h"
#include <sio/datamodel/Model.h>
#include <tdb/AreaSchemes.h>

namespace tdb {

// Database components that define purely geometric objects through vertices
// NOTE: this second template parameter only works with string, cant use size_t. Not currently considering a fix.
using IndexedVertices = sio::datamodel::IndexedDataTable<VertexScheme, std::string>;
using IndexedWaypoints = sio::datamodel::IndexedDataTable<WaypointScheme, WaypointScheme::UidType>;
using IndexedLinks = sio::datamodel::IndexedDataTable<LinkScheme, LinkScheme::UidType>;
using IndexedCells = sio::datamodel::IndexedDataTable<CellScheme, CellScheme::UidType>;
using IndexedObjects = sio::datamodel::IndexedDataTable<ObjectScheme, ObjectScheme::UidType>;
using IndexedZones = sio::datamodel::IndexedDataTable<ZoneScheme, ZoneScheme::UidType>;
using IndexedWeatherstations = sio::datamodel::IndexedDataTable<WeatherstationScheme, WeatherstationScheme::UidType>;
using IndexedErtvs = sio::datamodel::IndexedDataTable<ErtvScheme, ErtvScheme::UidType>;
using WindstrengthTable = sio::datamodel::DataTable<WindstrengthScheme >;
using Winddirection = sio::datamodel::DataTable<WinddirectionScheme>;
using CurrentTable = sio::datamodel::DataTable<CurrentScheme>;
using TideTable = sio::datamodel::DataTable<TideScheme>;
using IndexedWindstengthTables = std::unordered_map<std::string, WindstrengthTable>;
using IndexedWinddirectionTables = std::unordered_map<std::string, Winddirection>;
using IndexedCurrentTables = std::unordered_map<std::string, CurrentTable>;
using IndexedTideTables = std::unordered_map<std::string, TideTable>;



struct AreaDataBase
{
	sio::datamodel::DataTable<VertexScheme> vertexDataBase;
	sio::datamodel::DataTable<WaypointScheme> waypointDataBase;
	sio::datamodel::DataTable<LinkScheme> linkDataBase;
	sio::datamodel::DataTable<CellScheme> cellDataBase;
	sio::datamodel::DataTable<ObjectScheme> objectDataBase;
	sio::datamodel::DataTable<ZoneScheme> zoneDataBase;
	sio::datamodel::DataTable<WeatherstationScheme> weatherstationDataBase;
	sio::datamodel::DataTable<ErtvScheme> ertvDataBase;
	sio::datamodel::DataTable<WindstrengthScheme> windstrengthDataBase;
	sio::datamodel::DataTable<WinddirectionScheme> winddirectionDataBase;
	sio::datamodel::DataTable<CurrentScheme> currentDataBase;
	sio::datamodel::DataTable<TideScheme> tideDataBase;
};



class TDB_EXPORT AreaModel : public sio::datamodel::Model
{
public:
	AreaModel();

	bool loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames) final;

	void help() final;

	bool validate();

	void indexDataBase();

	inline AreaDataBase& getAreaDataBase() { return m_areaDataBase; }

	inline const AreaDataBase& getAreaDataBase() const { return m_areaDataBase; }

	inline const IndexedVertices& getVertices() const { return m_vertices; }

	inline const IndexedWaypoints& getWayPoints() const { return m_waypoints; }

	inline const IndexedLinks& getLinks() const { return m_links; }

	inline const IndexedCells& getCells() const { return m_cells; }

	inline const IndexedObjects& getObjects() const { return m_objects; }

	inline const IndexedZones& getZones() const { return m_zones; }

	inline const IndexedWeatherstations& getWeatherstations() const { return m_weatherstations; }

	inline const IndexedErtvs& getErtvs() const { return m_ertvs; }

	inline const IndexedWindstengthTables& getWindstrengthTables() const { return m_windStrengthTables; }

	inline const IndexedWinddirectionTables& getWinddirectionTables() const { return m_windDirectionTables; }

	inline const IndexedCurrentTables& getCurrentTables() const { return m_currentTables; }

	inline const IndexedTideTables& getTideTables() const { return m_tideTables; }

private:
	AreaDataBase m_areaDataBase;

	// Indexed data tables
	IndexedVertices m_vertices;
	IndexedWaypoints m_waypoints;
	IndexedLinks m_links;
	IndexedCells m_cells;
	IndexedObjects m_objects;
	IndexedZones m_zones;
	IndexedWeatherstations m_weatherstations;
	IndexedErtvs m_ertvs;
	IndexedWindstengthTables m_windStrengthTables;
	IndexedWinddirectionTables m_windDirectionTables;
	IndexedCurrentTables m_currentTables;
	IndexedTideTables m_tideTables;
};
} // namespace tdb
