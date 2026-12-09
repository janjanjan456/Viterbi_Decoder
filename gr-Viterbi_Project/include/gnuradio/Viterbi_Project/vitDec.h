/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_VITERBI_PROJECT_VITDEC_H
#define INCLUDED_VITERBI_PROJECT_VITDEC_H

#include <gnuradio/Viterbi_Project/api.h>
#include <gnuradio/sync_decimator.h>

namespace gr {
namespace Viterbi_Project {

/*!
 * \brief <+description of block+>
 * \ingroup Viterbi_Project
 *
 */
class VITERBI_PROJECT_API vitDec : virtual public gr::sync_decimator
{
public:
    typedef std::shared_ptr<vitDec> sptr;

    /*!
     * \brief Return a shared_ptr to a new instance of Viterbi_Project::vitDec.
     *
     * To avoid accidental use of raw pointers, Viterbi_Project::vitDec's
     * constructor is in a private implementation
     * class. Viterbi_Project::vitDec::make is the public interface for
     * creating new instances.
     */
    static sptr make();
};

} // namespace Viterbi_Project
} // namespace gr

#endif /* INCLUDED_VITERBI_PROJECT_VITDEC_H */
