// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <ssm/MeasureSchemes.h>

namespace ssm {

PilotAssistanceShipScheme::PilotAssistanceShipScheme()
	: m_shipUid("")
	, m_probability(0.0)
{
}



PilotAssistanceZoneScheme::PilotAssistanceZoneScheme()
	: m_zoneUid("")
	, m_probability(0.0)
{
}



ErtvOperationDataScheme::ErtvOperationDataScheme()
	: m_uid("")
	, m_dispatchTime(0.0)
	, m_lowestScale(0)
	, m_highestScale(12)
	, m_connectionTableUid("")
{
}



ErtvConnectionTablesScheme::ErtvConnectionTablesScheme()
	: m_uid("")
	, m_tableUid("")
	, m_scale(0)
	, m_probability(0.0)
{
}



ErtvObjectBlacklistScheme::ErtvObjectBlacklistScheme()
	: m_uid("")
	, m_objectUid("")
{
}
} // namespace ssm
