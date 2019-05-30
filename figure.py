#!/usr/bin/env python3
# -*- coding: utf-8 *-*

"""
Produce a plot for illustrating the photon count correction in `screen19`.
"""

from matplotlib import pyplot as plt, rcParams
import numpy as np
from scipy.special import erf, lambertw


rcParams.update({
    'font.family': 'serif',
    'font.size': 10,
    'text.usetex': True,
    'text.latex.preamble': r'\usepackage{libertine}'
                           r'\usepackage[libertine]{newtxmath}'
                           r'\usepackage[T1]{fontenc}',
})

# Some data points to chew on
φ = np.linspace(-.1, 3.6, 1000)

# Detector readout time
τ = .8

# Parameters of the Gaussian peak
centre = 1.75
σ_M = .35


def pixel(phi, half_open=True):
    """
    Get all the φ points belonging to a pixel centred at phi.
    """
    lower_bound = phi - .5 <= φ
    if half_open:
        upper_bound = φ < phi + .5
    else:
        upper_bound = φ <= phi + .5
    return φ[np.where(np.logical_and(lower_bound, upper_bound))]


def true_counts(phi):
    """
    Simply a Gaussian, centred at `centre`, with std. dev. `σ_M`.
    """
    return np.exp(-(phi - centre)**2 / (2 * σ_M**2))


def undercounted(phi):
    """
    Apply the detector undercounting effect.
    """
    full_peak = true_counts(phi)
    return full_peak * np.exp(-τ * full_peak)


def count_correction(flux):
    """
    Invert the detector undercounting effect.
    """
    return np.real(-lambertw(-flux * τ) / τ)


def avg_true(phi):
    """
    Average true flux for a pixel centred at `phi`.
    """
    upper = (phi + .5 - centre) / (np.sqrt(2) * σ_M)
    lower = (phi - .5 - centre) / (np.sqrt(2) * σ_M)
    return np.sqrt(2 * np.pi) * σ_M / 2 * (erf(upper) - erf(lower))


def avg_undercounted(phi):
    """
    Average undercounted flux for a pixel centred at `phi`.
    """
    return np.mean(undercounted(pixel(phi)))


def corrected_avg_undercounted(phi):
    """
    Corrected average undercounted flux for a pixel centred at `phi`.
    """
    return count_correction(avg_undercounted(phi))


def plot_averages(pixels):
    """
    Plot true, undercounted and corrected undercounted averages.
    """
    pixels = np.array(pixels, copy=False, ndmin=1)

    for pixel in pixels:
        upper_phi = pixel + .5
        lower_phi = pixel - .5

        averages = [
            avg_true(pixel),
            corrected_avg_undercounted(pixel),
            avg_undercounted(pixel),
        ]
        colours = ['r', 'k', 'b']

        plt.hlines(averages, lower_phi, upper_phi, lw=1, color=colours)
        for i, (avg, colour) in enumerate(zip(averages, colours)):
            lower = lower_phi + i/3
            upper = lower + 1/3
            plt.hlines(avg, lower, upper, colour, lw=2)


fig = plt.figure()
ax = plt.axes()
original_size = fig.get_size_inches()
fig.set_size_inches(3.05858 / original_size[0] * original_size)
fig.subplots_adjust(bottom=.16, top=.96)

plt.xlabel(r"Rotation angle, $\phi'$")
plt.ylabel(r'Flux, $\Phi$')

ax.set_xticks([.5, 1.5, centre, 2.5, 3.5])
ax.set_xticklabels([
    r'$\phi_0 - \Delta\phi$',
    r'$\phi_0$',
    r'$\phi$',
    r'$\phi_0 + \Delta\phi$',
    r'$\phi_0 + 2\Delta\phi$'
])
ax.set_yticks([1, avg_true(2), corrected_avg_undercounted(2)])
ax.set_yticklabels([r'$\hat\Phi$', r'$\bar\Phi$', r'$\Phi_\text{m}$'])

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')

plt.vlines([.5, 1.5, 2.5, 3.5], 0, 1.06, linestyles='--', alpha=.5, lw=1)
plt.vlines(centre, 0, 1, linestyles=':', alpha=.5, lw=1)
plt.hlines(avg_true(2), 0, 1.5, linestyles=':', alpha=.5, lw=1)
plt.hlines(corrected_avg_undercounted(2), 0, 1.5, linestyles=':', alpha=.5, lw=1)
φ_fill = pixel(2, half_open=False)
plt.fill_between(φ_fill, undercounted(φ_fill), 'b', alpha=.5)
plt.plot(φ, true_counts(φ), 'r')
plt.plot(φ, undercounted(φ), 'b')
plot_averages([1, 2, 3])

plt.savefig('figure.pdf')
