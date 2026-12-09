/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include"Viterbi_Algorithm.h"


namespace{
    inline int add_mod2(int a, int b)
    {
    return (a+b)%2;
    }


    inline uint32_t parity(uint32_t in)
    {
        in = in^(in>>1);
        in = in^(in>>2);
        in = in^(in>>4);
        in = in^(in>>8);
        in = in^(in>>16);
    return in&1;
    }
}

Viterbi_Algorithm::Viterbi_Algorithm()
{ 
    paths[0][0] = std::make_unique<Trellis_Path>(true);
    for(uint32_t state = 1; state < (1 << register_size); state++){
        paths[0][state] = std::make_unique<Trellis_Path>(false);
    }
    const_diag = gr::digital::constellation_qpsk::make();
}

//convolutional encoding and constellation mapping
inline gr_complex Viterbi_Algorithm::convEnc(uint32_t in) const
{
    uint32_t bit0 = parity(in & poly1);
    uint32_t bit1 = parity(in & poly2); 
        
    return const_diag->points()[(bit1 << 1) + bit0 ]; 
}

//calculates the previous node in the trellis diagram assuming the last dropped bit
inline uint32_t Viterbi_Algorithm::previous_node(uint32_t current_node, uint32_t bit) const
{
    return ((current_node >> 1) + (bit << (7 - 1)));
}

   
//helper function for updating best path to a node
inline void Viterbi_Algorithm::update_path(int prev_node, uint32_t state, gr_complex sample)
{
    auto path = std::make_unique<Trellis_Path>(*(paths[odd_even_step][prev_node]));

    path->shift_bit(state&1); // "send" bit is the LSB of the state,
    float branch_metric = std::abs(convEnc(state) - sample);
    path->add_to_path_metric(branch_metric);

    paths[add_mod2(odd_even_step,1)][state] = std::move(path);

    return;
}


void Viterbi_Algorithm::work(gr_complex sample)
{
    for(uint32_t state = 0; state < (1 << register_size) ; state++){
        
        //calculate possible previous nodes in Trellis diagram
        uint32_t pn0 = previous_node(state,0); 
        uint32_t pn1 = previous_node(state,1);

        //aliases to clean up code
        auto& path0 = paths[odd_even_step][pn0];
        auto& path1 = paths[odd_even_step][pn1];
        
        //both paths have finite path metric
        if(path0->is_active() && path1->is_active()){
            // the real step of the algorithm, choose path with smaller path metric
            if(path0->get_metric() < path1->get_metric()){
                update_path(pn0,state,sample);
            }
            else{
                update_path(pn1,state,sample);
            }
        }
        //handle cases involving infinite path metric
        else{
            if(path0->is_active()){
                update_path(pn0,state,sample);
            }
            else if(path1->is_active()){
                update_path(pn1,state,sample);
            }
            else{
                //mark that up till now no path with finite path metric has reached this node
                paths[add_mod2(odd_even_step,1)][state] = std::make_unique<Trellis_Path>(false);
            }
        }
    }
    odd_even_step = add_mod2(odd_even_step,1);
}

//finds path with minimal path metric under current paths and extracts bits 16 - 23 from Trellis_Path::bits and inverts their order 
uint8_t Viterbi_Algorithm::make_byte() 
{
    uint32_t mask = (1 + 2 + 4 + 8 + 16 + 32 + 64 + 128) << 16;
    float compare = paths[odd_even_step][0]->get_metric();
    uint32_t index  = 0;
    for(uint32_t state = 1 ; state < (1 << register_size); state++){
        if(paths[odd_even_step][state]->get_metric() < compare){
            compare = paths[odd_even_step][state]->get_metric();
            index = state;
        }
    }
    
    uint8_t temp1 = static_cast<uint8_t>(((paths[odd_even_step][index]->get_bits()) & mask) >> 16);
    uint8_t temp2 = 0;

    for(int i = 0; i < 8; i++){
        temp2 = temp2 + (((temp1 >> i) & 1) << (7-i));  
    }

    //normalize path metric to avoid numerical overflow
    for(uint32_t state; state < (1 << register_size); state++){
        paths[odd_even_step][state]->add_to_path_metric(-compare);
    }
    
    return temp2; 
}



