
file(GLOB_RECURSE SERVICE_FILES "${CMAKE_CURRENT_SOURCE_DIR}/test/*.cpp")


add_library(services STATIC ${SERVICE_FILES})
target_link_libraries(services PUBLIC logger)
target_include_directories(services PUBLIC ${CMAKE_SOURCE_DIR}/logger)
