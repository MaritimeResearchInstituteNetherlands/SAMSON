// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <sml/GeoUtils.h>
#include <sml/Vector.h>

#include <cmath>
#include <numbers> 



namespace sml {

/*
* Assuming input coordinates has sign of:
*  Northern latitudes from the Equator are positive, while southern latitudes are negative.
*  Longitudes east of the Prime Meridian are positive, while longitudes west are negative
*/
void GeoUtils::updateOrientation(Coordinate2D& start, Coordinate2D& end, const OriginDirFrom& originDirection) {

	if (originDirection.latDir == LatDir::South) {
		if (start.lat > end.lat) {
			std::swap(start.lat, end.lat);
		}
	}
	else {
		if (start.lat < end.lat) {
			std::swap(start.lat, end.lat);
		}
	}

	if (originDirection.lonDir == LonDir::West) {
		if (start.lon > end.lon) {
			std::swap(start.lat, end.lat);
		}
	}
	else {
		if (start.lon < end.lon) {
			std::swap(start.lon, end.lon);
		}
	}
}



double GeoUtils::distance(const Coordinate2D& a, const Coordinate2D& b)
{
	return std::abs(haversineDistanceWGS84(a, b));
}



Vector2d GeoUtils::projectToPlane(const Coordinate2D& origin, const Coordinate2D& coordinate)
{
	double pointLat_y = haversineDistanceWGS84(origin.lat, origin.lon, coordinate.lat, origin.lon);
	double pointLon_x = haversineDistanceWGS84(origin.lat, origin.lon, origin.lat, coordinate.lon);

	pointLat_y = (coordinate.lat > origin.lat) ? pointLat_y : -pointLat_y;
	pointLon_x = (coordinate.lon > origin.lon) ? pointLon_x : -pointLon_x;


	return Vector2d(pointLon_x, pointLat_y);
}



Coordinate2D GeoUtils::projectionToCoordinate(const Coordinate2D& origin, const Vector2d position)
{
	double lat = inverseHaversineDistanceWGS84(origin, position[1], 0);
	double lon = inverseHaversineDistanceWGS84(origin, position[0], 1);
	return Coordinate2D(lat, lon);
}



double GeoUtils::haversineDistanceWGS84(double lat1, double lon1, double lat2, double lon2) {
	const double dLat = (lat2 - lat1) * toRadian;
	const double dLon = (lon2 - lon1) * toRadian;
	const double rLat1 = lat1 * toRadian;
	const double rLat2 = lat2 * toRadian;
	const double c = asin(sqrt(sin(dLat / 2) * sin(dLat / 2) + cos(rLat1) * cos(rLat2) * sin(dLon / 2) * sin(dLon / 2)));
	return 2 * R_WG84_meter * c; // Distance in meters
}



double GeoUtils::haversineDistanceWGS84(const sml::Coordinate2D& a, const sml::Coordinate2D& b)
{
	return haversineDistanceWGS84(a.lat, a.lon, b.lat, b.lon);
}


// direction = 0 -> lat
// direction = 1 -> lon
// Check if we need to support other directions
double GeoUtils::inverseHaversineDistanceWGS84(const sml::Coordinate2D& origin, double distance, int direction)
{
	// dir = 0: lon2 = lon1, dlon = 0
	if (direction == 0) {
		double dlat = distance / R_WG84_meter;
		double lat2 = dlat * toDegree + origin.lat;
		return lat2;
	}
	else if (direction == 1) {
		// dir = 1, lat2 = lat1, dlat = 0 rlat1 = rlat2
		auto rLat = origin.lat * toRadian;
		double dLon = 2.0 * asin(sin(distance / (2.0 * R_WG84_meter)) / cos(rLat));
		double lon2 = dLon * toDegree + origin.lon;
		return lon2;
	}
	else {
		std::cout << "Calling unsupported function. " << std::endl;
		return 0.0;
	}
}
} // namespace sml
