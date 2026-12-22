// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include <ssm/MeasureModel.h>
#include <sml/Vector.h>
#include <sml/Coordinate.h>
#include <tdb/AreaModel.h>

namespace ssm {

struct Ertv
{
	double dispatchTime;
	sml::Coordinate2D location;
	std::array<double, 13> velocity;
	std::array<double, 13> failure;
	std::array<bool, 13> available;
};



struct ErtvModel 
{
	std::array<double, 13> duration;
	std::array<double, 13> failure;
};


ErtvModel CreateErtvModel(const std::vector<Ertv>& ertvs, const std::vector<sml::Vector2d>& positions, const sml::Vector2d& collisionPoint);

} // namespace ssm