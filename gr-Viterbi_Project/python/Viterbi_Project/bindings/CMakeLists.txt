# Copyright 2020 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

########################################################################
# Check if there is C++ code at all
########################################################################
if(NOT Viterbi_Project_sources)
    message(STATUS "No C++ sources... skipping python bindings")
    return()
endif(NOT Viterbi_Project_sources)

########################################################################
# Check for pygccxml
########################################################################
gr_python_check_module_raw("pygccxml" "import pygccxml" PYGCCXML_FOUND)

include(GrPybind)

########################################################################
# Python Bindings
########################################################################

list(APPEND Viterbi_Project_python_files
    convEnc_python.cc
    vitDec_python.cc python_bindings.cc)

gr_pybind_make_oot(Viterbi_Project ../../.. gr::Viterbi_Project "${Viterbi_Project_python_files}")

# copy bindings extension for use in QA test module
add_custom_command(
    TARGET Viterbi_Project_python
    POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy $<TARGET_FILE:Viterbi_Project_python>
            ${PROJECT_BINARY_DIR}/test_modules/gnuradio/Viterbi_Project/)

install(
    TARGETS Viterbi_Project_python
    DESTINATION ${GR_PYTHON_DIR}/gnuradio/Viterbi_Project
    COMPONENT pythonapi)
