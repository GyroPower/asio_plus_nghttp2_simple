#server
file(GLOB_RECURSE SERVER_FILES "${CMAKE_CURRENT_SOURCE_DIR}/src/*.cpp")

add_executable(http2_server_byPower ${SERVER_FILES})
target_compile_options(http2_server_byPower PRIVATE $<$<CXX_COMPILER_ID:Clang>:-stdlib=libc++>)


if(WIN32)
  target_link_options(http2_server_byPower PRIVATE -static-libstdc++)

  add_compile_definitions(http2_server_byPower PRIVATE _WIN32_WINNT=0x0A00)

  target_compile_definitions(http2_server_byPower PRIVATE NGHTTP2_STATICLIB)

  target_link_libraries(http2_server_byPower asio::asio Threads::Threads OpenSSL::SSL OpenSSL::Crypto ws2_32 mswsock libnghttp2::libnghttp2)

else()

  target_compile_definitions(http2_server_byPower PRIVATE NGHTTP2_STATICLIB)

  target_link_libraries(http2_server_byPower PRIVATE
    asio::asio
    OpenSSL::SSL
    OpenSSL::Crypto
    Threads::Threads
    libnghttp2::libnghttp2
    services
  )


endif()

target_include_directories(http2_server_byPower PRIVATE
${CMAKE_CURRENT_SOURCE_DIR} ${CMAKE_SOURCE_DIR}/services)


