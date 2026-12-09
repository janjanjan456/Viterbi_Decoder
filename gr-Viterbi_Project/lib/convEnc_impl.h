/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_VITERBI_PROJECT_CONVENC_IMPL_H
#define INCLUDED_VITERBI_PROJECT_CONVENC_IMPL_H

#include <gnuradio/Viterbi_Project/convEnc.h>
#include <gnuradio/digital/constellation.h>

namespace gr {
namespace Viterbi_Project {

class convEnc_impl : public convEnc
{
private:
    uint32_t state = 0;
    gr :: digital :: constellation_qpsk :: sptr const_diag ;

    //Bitmasks for (7,1/2) convolution code NASA standard https://en.wikipedia.org/wiki/Convolutional_code#/media/File:Conv_code_177_133.png
    uint32_t poly1 = 1 + 2 + 4 + 8 + 64;
    uint32_t poly2 = 1 + 4 + 8 + 32 + 64;

public:
    convEnc_impl();
    ~convEnc_impl();

    // Where all the action really happens
    int work(int noutput_items,
             gr_vector_const_void_star& input_items,
             gr_vector_void_star& output_items);
};

} // namespace Viterbi_Project
} // namespace gr

#endif /* INCLUDED_VITERBI_PROJECT_CONVENC_IMPL_H */
