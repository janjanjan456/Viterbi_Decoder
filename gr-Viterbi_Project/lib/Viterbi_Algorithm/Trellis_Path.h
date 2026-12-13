/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include <cstdint>

class Trellis_Path{
private:
    float path_metric = 0;
    uint32_t bits = 0;
    bool active; //realizes infinite path_metric in the beginning of the algorithm
public:

    Trellis_Path(): active(false){}

    Trellis_Path(bool a): active(a){}
   
    bool is_active() const
    {
        return active;
    }

    void shift_bit(uint32_t bit)
    {
        bits = (bits << 1) + bit;
    }

    uint32_t get_bits() const
    {
        return bits;
    }

    void add_to_path_metric(float in)
    {
        path_metric = path_metric + in;
    }

    float get_metric() const 
    {
        return path_metric;
    }

};