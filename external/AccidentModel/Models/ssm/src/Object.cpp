// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <ssm/Object.h>

namespace ssm
{
Object::Object(const size_t& index, const sio::datamodel::Data<tdb::ObjectScheme>& objectScheme, const std::vector<sml::Coordinate2D>& coordinates, bool ertvObject)
	: base(index, objectScheme, coordinates)
	, m_useErtv(ertvObject)
{
}



} // namespace ssm
