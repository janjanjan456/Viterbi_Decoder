/* -*- c++ -*- */
/*
 * Copyright 2026 Jan <janjanjan456@mailbox.org>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_VITERBI_PROJECT_CONVENC_H
#define INCLUDED_VITERBI_PROJECT_CONVENC_H

#include <gnuradio/Viterbi_Project/api.h>
#include <gnuradio/sync_interpolator.h>

namespace gr {
namespace Viterbi_Project {

/*!
 * \brief <+description of block+>
 * \ingroup Viterbi_Project
 *
 */
class VITERBI_PROJECT_API convEnc : virtual public gr::sync_interpolator
{
public:
    typedef std::shared_ptr<convEnc> sptr;

    /*!
     * \brief Return a shared_ptr to a new instance of Viterbi_Project::convEnc.
     *
     * To avoid accidental use of raw pointers, Viterbi_Project::convEnc's
     * constructor is in a private implementation
     * class. Viterbi_Project::convEnc::make is the public interface for
     * creating new instances.
     */
    static sptr make();
};

} // namespace Viterbi_Project
} // namespace gr

#endif /* INCLUDED_VITERBI_PROJECT_CONVENC_H */
