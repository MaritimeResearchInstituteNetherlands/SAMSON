// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include <sio/datamodel/IIdentifiable.h>
#include <tdb/TrafficSchemes.h>
#include <sio/csv/csv_iarchive.h>
#include <sio/csv/csv_oarchive.h>

namespace ssm
{

class PilotAssistanceShipScheme : public sio::datamodel::IIdentifiable
{
public:
	using UidType = std::string;

	PilotAssistanceShipScheme();

	inline const std::string getUID() const override { return m_shipUid; }

	inline const tdb::ShipCategoryScheme::UidType getShipUID() const { return m_shipUid; }

	inline const double getProbability() const { return m_probability; }

	template<class Archive>
	void serialize(Archive& ar, const unsigned int version)
	{
		ar& boost::serialization::make_nvp("ship_uid", m_shipUid);
		ar& boost::serialization::make_nvp("probability", m_probability);
	}

private:
	tdb::ShipCategoryScheme::UidType m_shipUid;
	double m_probability;
};



class PilotAssistanceZoneScheme : public sio::datamodel::IIdentifiable
{
public:
	using UidType = std::string;

	PilotAssistanceZoneScheme();

	inline const std::string getUID() const override { return m_zoneUid; }

	inline const tdb::ShipCategoryScheme::UidType getZoneUID() const { return m_zoneUid; }

	inline const double getProbability() const { return m_probability; }

	template<class Archive>
	void serialize(Archive& ar, const unsigned int version)
	{
		ar& boost::serialization::make_nvp("zone_uid", m_zoneUid);
		ar& boost::serialization::make_nvp("probability", m_probability);
	}

private:
	tdb::ZoneScheme::UidType m_zoneUid;
	double m_probability;
};



class ErtvOperationDataScheme : public sio::datamodel::IIdentifiable
{
public: 
	using UidType = std::string;

	ErtvOperationDataScheme();

	inline const std::string getUID() const override { return m_uid; }

	inline double getDispatchTime() const { return m_dispatchTime; }

	inline size_t getLowestScale() const { return m_lowestScale; }

	inline size_t getHighestScale() const { return m_highestScale; }

	inline std::string getConnectionTableUid() const { return m_connectionTableUid; }

	template<class Archive>
	void serialize(Archive& ar, const unsigned int version)
	{
		ar& boost::serialization::make_nvp("uid", m_uid);
		ar& boost::serialization::make_nvp("dispatch_time", m_dispatchTime);
		ar& boost::serialization::make_nvp("lowest_scale", m_lowestScale);
		ar& boost::serialization::make_nvp("highest_scale", m_highestScale);
		ar& boost::serialization::make_nvp("connection_table_uid", m_connectionTableUid);
	}

private:
	std::string m_uid;
	double m_dispatchTime;
	size_t m_lowestScale;
	size_t m_highestScale;
	std::string m_connectionTableUid;
};



class ErtvConnectionTablesScheme : public sio::datamodel::IIdentifiable
{
public:
	using UidType = std::string;

	ErtvConnectionTablesScheme();

	inline const std::string getUID() const override { return m_uid; }

	inline const std::string getTableUid() const { return m_tableUid; }

	inline const size_t getScale() const { return m_scale; }

	inline double getProbability() const{ return m_probability; }

	template<class Archive>
	void serialize(Archive& ar, const unsigned int version)
	{
		ar& boost::serialization::make_nvp("uid", m_uid);
		ar& boost::serialization::make_nvp("table_uid", m_tableUid);
		ar& boost::serialization::make_nvp("scale", m_scale);
		ar& boost::serialization::make_nvp("probabilty", m_probability);
	}

private:
	std::string m_uid;
	std::string m_tableUid;
	size_t m_scale;
	double m_probability;
};



class ErtvObjectBlacklistScheme :public sio::datamodel::IIdentifiable
{
public:
	using UidType = std::string;

	ErtvObjectBlacklistScheme();

	inline const std::string getUID() const override { return m_uid; }

	inline const std::string getObjectUid() const { return m_objectUid; }

	template<class Archive>
	void serialize(Archive& ar, const unsigned int version)
	{
		ar& boost::serialization::make_nvp("uid", m_uid);
		ar& boost::serialization::make_nvp("object_uid", m_objectUid);
	}

private:
	std::string m_uid;
	std::string m_objectUid;
};
} // namespace ssm

