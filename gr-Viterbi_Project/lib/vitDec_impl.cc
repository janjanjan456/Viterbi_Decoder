/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "vitDec_impl.h"
#include <gnuradio/io_signature.h>

namespace gr {
namespace Viterbi_Project {


using input_type = gr_complex;
using output_type = uint8_t;
vitDec::sptr vitDec::make() { return gnuradio::make_block_sptr<vitDec_impl>(); }


/*
 * The private constructor
 */
vitDec_impl::vitDec_impl()
    : gr::sync_decimator("vitDec",
                         gr::io_signature::make(
                             1 /* min inputs */, 1 /* max inputs */, sizeof(input_type)),
                         gr::io_signature::make(1 /* min outputs */,
                                                1 /*max outputs */,
                                                sizeof(output_type)),
                         8 /*<+decimation+>*/)
{
}

/*
 * Our virtual destructor.
 */
vitDec_impl::~vitDec_impl() {}

int vitDec_impl::work(int noutput_items,
                      gr_vector_const_void_star& input_items,
                      gr_vector_void_star& output_items)
{
    auto in = static_cast<const input_type*>(input_items[0]);
    auto out = static_cast<output_type*>(output_items[0]);

    for(int i = 0; i < noutput_items*8; i++ ){
        if((i % 8) == 0){
            out[i/8] = vit_alg.make_byte();
        }
        vit_alg.work(in[i]);
    }

    // Tell runtime system how many output items we produced.
    return noutput_items;
}

} /* namespace Viterbi_Project */
} /* namespace gr */
