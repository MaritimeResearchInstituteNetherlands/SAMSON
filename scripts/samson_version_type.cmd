@echo off

set "SAMSON_VERSION_TYPE=develop"
set "BRANCH=%bamboo_planRepository_branchDisplayName%"
if "%BRANCH%"=="develop" (
    set "SAMSON_VERSION_TYPE=ci-%bamboo_buildnumber%"
) else if "%BRANCH:~0,8%"=="release/" (
    set "SAMSON_VERSION_TYPE=rc-%bamboo_buildnumber%"
) else if "%BRANCH%"=="main" (
    set "SAMSON_VERSION_TYPE=release"
) 