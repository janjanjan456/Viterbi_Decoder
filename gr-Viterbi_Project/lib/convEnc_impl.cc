/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "convEnc_impl.h"
#include <gnuradio/io_signature.h>


 namespace {

    inline uint8_t parity ( uint32_t in ) { // helper function to calculate parity
    in = in ^( in>>1) ;
    in = in ^( in>>2) ;
    in = in ^( in>>4) ;
    in = in ^( in>>8) ;
    in = in ^( in>>16) ;
    return static_cast < uint8_t >( in &1) ;
}
}


namespace gr {
namespace Viterbi_Project {


using input_type = uint8_t;
using output_type = gr_complex;
convEnc::sptr convEnc::make() { return gnuradio::make_block_sptr<convEnc_impl>(); }


/*
 * The private constructor
 */
convEnc_impl::convEnc_impl()
    : gr::sync_interpolator(
          "convEnc",
          gr::io_signature::make(
              1 /* min inputs */, 1 /* max inputs */, sizeof(input_type)),
          gr::io_signature::make(
              1 /* min outputs */, 1 /*max outputs */, sizeof(output_type)),
          8 /*<+interpolation+>*/)
{
    const_diag = gr::digital::constellation_qpsk::make();
}

/*
 * Our virtual destructor.
 */
convEnc_impl::~convEnc_impl() {}

int convEnc_impl::work(int noutput_items,
                       gr_vector_const_void_star& input_items,
                       gr_vector_void_star& output_items)
{
    auto in = static_cast<const input_type*>(input_items[0]);
    auto out = static_cast<output_type*>(output_items[0]);

    for ( int i = 0; i < noutput_items /8; i ++) {
        for ( int j = 0; j < 8; j ++) {
            state = ( state << 1) + (( in [ i ] >> j ) & 1) ; // insert single bit to shift register
            
            uint8_t bit0 =  parity ( state & poly1 ) ; // calculate first bit
            uint8_t bit1 =  parity ( state & poly2 ) ; // calculate second bit

            out [8* i + j ] = const_diag -> points () [( bit1 << 1) + bit0 ]; // apply QPSK constellation
        }
    }

    // Tell runtime system how many output items we produced.
    return noutput_items;
}

} /* namespace Viterbi_Project */
} /* namespace gr */
