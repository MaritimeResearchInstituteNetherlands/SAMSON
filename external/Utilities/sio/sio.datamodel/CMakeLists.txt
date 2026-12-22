samson_define_module(sio.datamodel)

target_link_libraries(${PROJECT_NAME} PUBLIC sio.logger sio.csv)

samson_install_dependencies(${PROJECT_NAME})