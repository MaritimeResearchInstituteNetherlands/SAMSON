// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#pragma once

#include <vector>
#include <string>
#include <sml/AngleBounds.h>

namespace ssm {

struct BaseCoefficients
{
	// Numerical discretisation parameters
	double maxSubLinkBinSize;				// Maximum bin size of a sub link [m]
	double maxSubCellGridSize;				// Maximum cell grid size [m]
	size_t numSubCellLink;					// Number of subcells per linkcell object
	size_t numTideSamples;					// Number of tide simulations for a given period
	size_t numAngularBins;					// Number of bins in a discretised circle

	// Drift model parameters
	double g;								// Gravitational acceleration [m/s]
	double rhoWater;						// Water density [kg/m^3]
	double rhoAir;							// Air density [kg/m^3]
	double hullDragCoefficient;				// Hull drag coefficient [-]
	double windDragCoefficient;				// Wind drag coefficient [-]
	std::vector<double> windSpeeds;			// Windspeeds given a certain wind scale [m/s]
	std::vector<double> peakPeriod;			// Wave peak period given a certain wind scale [m/s]

	// Ram exposure parameters
	double ramSigma;						// Spread of ramming directions
	double ramRadius;						// Maximum ram distance

	// Anchor failure measure parameters
	std::vector<double> pAnchorFailure;

	// Minimum passing measure parameters
	double passingDistanceObjectArea;		// Object area threshold for applying the minimumPassingDistance measure [-]
	double minimumPassingDistance;			// For small objects the minimum passing distance is always this value [-]

	// Avoidance measure parameters
	double avoidanceFactor;					// Factor in an exponential probability function 
};



class ModelCoefficients
{
public:
	static inline ModelCoefficients& get()
	{
		static ModelCoefficients instance;
		return instance;
	}

	void setCoefficients(std::string accuracyLevel);

	static const double getWindSpeed(const size_t scale) { return scale < 13 ? m_data.windSpeeds[scale] : -1.0; }

	static const double getPeakPeriod(const size_t scale) { return scale < 13 ? m_data.peakPeriod[scale] : -1.0; }

	static const double getAnchorFailure(const size_t scale) { return scale < 13 ? m_data.pAnchorFailure[scale] : -1.0; }

	static const double g() { return m_data.g; }

	static const double rhoWater() { return m_data.rhoWater; }

	static const double rhoAir() { return m_data.rhoAir; }

	static const double hullDragCoefficient() { return m_data.hullDragCoefficient; }

	static const double windDragCoefficient() { return m_data.windDragCoefficient; }

	static const double passingDistanceobjectArea() { return m_data.passingDistanceObjectArea; }

	static const double minimumPassingDistance() { return m_data.minimumPassingDistance; }

	static const double avoidanceFactor() { return m_data.avoidanceFactor; }

	static const double maxSubLinkBinSize() { return m_data.maxSubLinkBinSize; }

	static const double maxSubCellGridSize() { return m_data.maxSubCellGridSize; }

	static const size_t numSubCellLink() { return m_data.numSubCellLink; }

	static const size_t numTideSamples() { return m_data.numTideSamples; }

	static const double ramSigma() { return m_data.ramSigma; }

	static const double ramRadius() { return m_data.ramRadius; }

	static const size_t numAngularBins() { return m_data.numAngularBins; }

	static const double maxAngularBinSize() { return m_maxAngularBinSize; }

	static const sml::AngleBounds& localRamBounds() { return m_localRamBounds; }

private:
	ModelCoefficients();

	~ModelCoefficients() = default;

	void CoefficientsNormal(BaseCoefficients& model);

	static sml::AngleBounds m_localRamBounds;
	static double m_maxAngularBinSize;
	static BaseCoefficients m_data;
};

} // namespace ssm

