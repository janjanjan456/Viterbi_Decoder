/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_VITERBI_PROJECT_VITDEC_IMPL_H
#define INCLUDED_VITERBI_PROJECT_VITDEC_IMPL_H

#include <gnuradio/Viterbi_Project/vitDec.h>

//added by Jan
#include"Viterbi_Algorithm/Viterbi_Algorithm.h"



namespace gr {
namespace Viterbi_Project {

class vitDec_impl : public vitDec
{
private:
    
    Viterbi_Algorithm vitAlg;

public:
    vitDec_impl();
    ~vitDec_impl();

    // Where all the action really happens
    int work(int noutput_items,
             gr_vector_const_void_star& input_items,
             gr_vector_void_star& output_items);
};

} // namespace Viterbi_Project
} // namespace gr

#endif /* INCLUDED_VITERBI_PROJECT_VITDEC_IMPL_H */
