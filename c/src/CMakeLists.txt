add_library(text_utils STATIC text_utils.c)
target_include_directories(text_utils PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})

# For each Yatzy version N: a library yatzyN, and a command-line program yatzyN_cli for TextTest
foreach (version 1 2 3)
    add_library(yatzy${version} STATIC yatzy${version}.c yatzy${version}_input.c)
    target_include_directories(yatzy${version} PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})
    target_link_libraries(yatzy${version} PRIVATE text_utils)

    add_executable(yatzy${version}_cli cli.c)
    target_link_libraries(yatzy${version}_cli PRIVATE yatzy${version} text_utils)
endforeach ()
