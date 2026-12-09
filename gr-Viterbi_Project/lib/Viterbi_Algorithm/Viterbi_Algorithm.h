/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */


#include"Trellis_Path.h"

#include <array>
#include <memory>
#include <cstdint>

#include<gnuradio/gr_complex.h>
#include<gnuradio/digital/constellation.h>

constexpr uint32_t register_size = 7;

class Viterbi_Algorithm{
private:
    //shared pointer to QPSK constellation diagram
    gr::digital::constellation_qpsk::sptr const_diag;
    //we alternate the role of two arrays, one to read and one to write to in each step of the algorithm
    std::array<std::array<std::unique_ptr<Trellis_Path>, (1 << register_size)>,2> paths;

    //count mod 2 to realize above
    int odd_even_step = 0;

    //Bitmasks for (7,1/2) convolution code NASA standard https://en.wikipedia.org/wiki/Convolutional_code#/media/File:Conv_code_177_133.png
    const uint32_t poly1 = 1 + 2 + 4 + 8 + 64;
    const uint32_t poly2 = 1 + 4 + 8 + 32 + 64;

    //convolutional encoding and constellation mapping
    inline gr_complex convEnc(uint32_t in) const;
    //calculates the previous node in the trellis diagram assuming the last dropped bit
    inline uint32_t previous_node(uint32_t current_node, uint32_t bit) const;
    //helper function for updating best path to a node
    inline void update_path(int prev_node, uint32_t state, gr_complex sample);
   
public:
    Viterbi_Algorithm();
    //execute alghorithm on complex sample, user has to execute make_byte() and then work 8 times and so on , assumes that shift_register is initialized to zero in the begining
    void work(gr_complex);
    //finds path with minimal path metric under current paths and extracts bits 16 - 23 from Trellis_Path::bits and inverts their order 
    //not const shift path metrics of Trellis_Paths
    uint8_t make_byte ();
};