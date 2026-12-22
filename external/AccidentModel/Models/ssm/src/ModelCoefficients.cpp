// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <numbers>
#include <ssm/ModelCoefficients.h>
#include <sio/logger/api.h>

namespace ssm {

// Initialise coefficients
BaseCoefficients ModelCoefficients::m_data;
sml::AngleBounds ModelCoefficients::m_localRamBounds;
double ModelCoefficients::m_maxAngularBinSize;

ModelCoefficients::ModelCoefficients()
{}



void ModelCoefficients::setCoefficients(std::string accuracyLevel)
{
	if (accuracyLevel == "normal") {
		CoefficientsNormal(m_data);
	}
	else {
		LogWarning("Unknown accuracty level: " << accuracyLevel);
	}

	// Finish setup
	m_localRamBounds = sml::AngleBounds(sml::normalisedPositiveAngles(-3.0 * m_data.ramSigma),
		sml::normalisedPositiveAngles(3.0 * m_data.ramSigma),
		6.0 * m_data.ramSigma);
	m_maxAngularBinSize = 2.0 * std::numbers::pi / numAngularBins();

	// Print info
	LogInfo("Model parameters with accuractLevel " << accuracyLevel << ".");
	LogInfo("Numerical discretisation parameters");
	LogInfo("- Maximum size of a sub link bin in linkobject-interactions in [m]: " << maxSubLinkBinSize());
	LogInfo("- Maximum edge length of a sub cell in a cell-interaction in [m]: " << maxSubCellGridSize());
	LogInfo("- Number of sub cells in a linkcell-interaction: " << numSubCellLink());
	LogInfo("- Number of tide samples taken during the tide period: " << numTideSamples());
	LogInfo("- Number of angular bins in a polar discretisation: " << numAngularBins());

	LogInfo("Drift model parameters:");
	LogInfo("- Gravitational acceleration in [m/s^2]: " << g());
	LogInfo("- Water density in [kg/m^3]: " << rhoWater());
	LogInfo("- Air density in [kg/m^3]: " << rhoAir());
	LogInfo("- Hull drag coefficient: " << hullDragCoefficient());
	LogInfo("- wind drag coefficient: " << windDragCoefficient());
	LogInfo("- Scale dependent wind speed in [m/s] and peak period in [1/s]:")
		for (size_t i = 0; i < 13; i++) {
			LogInfo("-- Scale: " << i << ", wind speed: " << getWindSpeed(i) << ", peak period: " << getPeakPeriod(i));
		}

	LogInfo("Ram model parameters:");
	LogInfo("- Standard deviation of the ram direction distribution in [rad]: " << ramSigma());
	LogInfo("- Radius where a ram event can occur in [m]: " << ramRadius());

	LogInfo("Anchoring measure parameters:");
	for (size_t i = 0; i < 13; i++) {
		LogInfo("- Scale: " << i << ", anchor failure probability: " << getAnchorFailure(i));
	}

	LogInfo("Minimum passing distance measure parameters:");
	LogInfo("- Object area upper limit for applicability of the minimum passing distance measure in [m^2]: " << passingDistanceobjectArea());
	LogInfo("- Minimum passing distance in [m]: " << minimumPassingDistance());

	LogInfo("Avoidance measure parameters:")
	LogInfo("- Factor a in the avoidance probability: " << avoidanceFactor());
}



void ModelCoefficients::CoefficientsNormal(BaseCoefficients& model)
{
	model.maxSubLinkBinSize = 200.0;
	model.maxSubCellGridSize = 200.0;
	model.numSubCellLink = 20;
	model.numTideSamples = 10;
	model.numAngularBins = 64;

	model.g = 9.813;
	model.rhoWater = 1025.0;
	model.rhoAir = 1.23;
	model.hullDragCoefficient = 0.8;
	model.windDragCoefficient = 0.9;
	model.windSpeeds.resize(13);
	model.windSpeeds[0] = 0.001;
	model.windSpeeds[1] = 1.003;
	model.windSpeeds[2] = 2.57;
	model.windSpeeds[3] = 4.37;
	model.windSpeeds[4] = 6.95;
	model.windSpeeds[5] = 9.77;
	model.windSpeeds[6] = 12.59;
	model.windSpeeds[7] = 15.68;
	model.windSpeeds[8] = 19.02;
	model.windSpeeds[9] = 22.62;
	model.windSpeeds[10] = 26.47;
	model.windSpeeds[11] = 30.58;
	model.windSpeeds[12] = 35.23;
	model.peakPeriod.resize(13);
	model.peakPeriod[0] = 0.001;
	model.peakPeriod[1] = 0.78;
	model.peakPeriod[2] = 1.87;
	model.peakPeriod[3] = 3.06;
	model.peakPeriod[4] = 4.62;
	model.peakPeriod[5] = 6.21;
	model.peakPeriod[6] = 7.7;
	model.peakPeriod[7] = 9.24;
	model.peakPeriod[8] = 10.81;
	model.peakPeriod[9] = 12.44;
	model.peakPeriod[10] = 14.09;
	model.peakPeriod[11] = 15.79;
	model.peakPeriod[12] = 17.44;

	model.pAnchorFailure.resize(13);
	model.pAnchorFailure[0] = 0.01;
	model.pAnchorFailure[1] = 0.01;
	model.pAnchorFailure[2] = 0.01;
	model.pAnchorFailure[3] = 0.01;
	model.pAnchorFailure[4] = 0.035;
	model.pAnchorFailure[5] = 0.07;
	model.pAnchorFailure[6] = 0.126;
	model.pAnchorFailure[7] = 0.21;
	model.pAnchorFailure[8] = 0.35;
	model.pAnchorFailure[9] = 0.49;
	model.pAnchorFailure[10] = 0.63;
	model.pAnchorFailure[11] = 0.7;
	model.pAnchorFailure[12] = 1.0;

	model.passingDistanceObjectArea = 40000;
	model.minimumPassingDistance = 500.0;
	model.ramSigma = 0.2529;
	model.ramRadius = 20000;
	model.avoidanceFactor = -0.1;
}

} // namespace ssm