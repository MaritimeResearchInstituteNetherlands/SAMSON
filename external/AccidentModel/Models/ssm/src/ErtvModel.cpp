// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <ssm/ErtvModel.h>
#include <sml/Coordinate.h>
#include <tdb/AreaSchemes.h>
#include <numeric>

namespace ssm {

ErtvModel CreateErtvModel(const std::vector<Ertv>& ertvs, const std::vector<sml::Vector2d>& positions, const sml::Vector2d& collisionPoint)
{
	std::vector<double> distances(ertvs.size());
	std::transform(distances.begin(), distances.end(), positions.begin(), distances.begin(),
		[&](const double& val, const sml::Vector2d& position) { return (collisionPoint - position).norm(); });

	// Generate index list with closest ertv first
	std::vector<size_t> indices(ertvs.size());
	std::iota(indices.begin(), indices.end(), 0);
	std::sort(indices.begin(), indices.end(),
		[&](size_t a, size_t b) {
			return distances[a] < distances[b];
		});

	// Fill in the ErtvModel
	ErtvModel model;
	for (size_t scale = 0; scale < 13; scale++) {
		double failure = 1.0;
		double duration = 0.0;

		for (size_t index : indices) {
			const auto& ertv = ertvs[index];
			if (ertv.available[scale]) {
				failure = ertv.failure[scale];
				duration = ertv.dispatchTime + distances[index] / ertv.velocity[scale];
				break;
			}
		}
		

		model.failure[scale] = failure;
		model.duration[scale] = duration;
	}
	return model;
}
} // namespace ssm