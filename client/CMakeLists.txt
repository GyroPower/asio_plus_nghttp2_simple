#client
file(GLOB_RECURSE CLIENT_FILES "${CMAKE_CURRENT_SOURCE_DIR}/*.cpp")

add_executable(http2_client_byPower ${CLIENT_FILES})

if(WIN32)
  target_link_libraries(http2_client_byPower PRIVATE
  ws2_32 mswsock
  asio::asio
    OpenSSL::SSL
    OpenSSL::Crypto
    Threads::Threads
  )
else()
  target_link_libraries(http2_client_byPower PRIVATE
  asio::asio
    OpenSSL::SSL
    OpenSSL::Crypto
    Threads::Threads
  )

endif()

target_include_directories(http2_client_byPower PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})


