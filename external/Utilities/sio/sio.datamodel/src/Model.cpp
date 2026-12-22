// Copyright (c) 2026, MARIN, Maritime Research Institute Netherlands.
//
// Licensed under the European Union Public Licence (EUPL), Version 1.2.
// You may not use this work except in compliance with the Licence.
// You may obtain a copy of the Licence at:
//
// https://eupl.eu/1.2/en/

#include <sio/datamodel/Model.h>

namespace sio {
namespace datamodel {

Model::Model() 
{
}



bool Model::loadModel(const std::string& path, std::unordered_map<std::string, std::vector<std::string>>& filenames) 
{ 
	return true; 
};



void Model::help()
{ 
	LogError("Empty help implementation"); 
}

} // namespace datamodel
} // namespace sio