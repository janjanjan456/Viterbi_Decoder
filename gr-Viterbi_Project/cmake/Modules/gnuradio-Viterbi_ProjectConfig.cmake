find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_VITERBI_PROJECT gnuradio-Viterbi_Project)

FIND_PATH(
    GR_VITERBI_PROJECT_INCLUDE_DIRS
    NAMES gnuradio/Viterbi_Project/api.h
    HINTS $ENV{VITERBI_PROJECT_DIR}/include
        ${PC_VITERBI_PROJECT_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_VITERBI_PROJECT_LIBRARIES
    NAMES gnuradio-Viterbi_Project
    HINTS $ENV{VITERBI_PROJECT_DIR}/lib
        ${PC_VITERBI_PROJECT_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-Viterbi_ProjectTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_VITERBI_PROJECT DEFAULT_MSG GR_VITERBI_PROJECT_LIBRARIES GR_VITERBI_PROJECT_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_VITERBI_PROJECT_LIBRARIES GR_VITERBI_PROJECT_INCLUDE_DIRS)
