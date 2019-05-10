Welcome to the screen19 wiki!

## Mosaicity correction
Some scribbled notes about the 'mosaicity correction' (i.e. approximate determination of maximum instantaneous flux) in _screen19_.

### The problem
Photon counting detectors are paralysable, meaning that after a photon is detected at a pixel, there is a short dead time during which the pixel is inactive.  This means that some photons go undetected and the higher the frequency of incident photons, the larger the proportion that go missing.  The detected count rate for a given pixel can be modelled as

[[images/equation_1.svg]]

where [[images/equation_1a.svg]] is the true rate of incident photons.  Up to a point, the detector corrects for this under-counting — the total intensity for each pixel in a given exposure is multiplied by a correction factor.  However, there is an implicit assumption that the flux incident on each pixel does not vary significantly during the exposure.  Because the correction is applied to the total measured intensity (effectively correcting a time-average of the measured flux), a large variation in the instantaneous flux will lead to undetected under-counting as the pixel is overloaded during part of the exposure.  In a standard rotation/oscillation single-crystal X-ray diffraction experiment, this effect will be particularly significant when the angular dispersion of a reflection is much smaller than the angle swept during the exposure, since the time-averaged flux will then be a poor estimate of the peak flux.  Such small, bright reflections are often a feature of small-molecule crystallography.

### The solution
_screen19_ attempts to warn the user of the presence of instantaneously overloaded pixels by calculating the profile of the reflections and estimating the peak instantaneous flux [[images/equation_1b.svg]] from the recorded pixel intensity, [[images/equation_1c.svg]], where [[images/equation_1d.svg]] is the time-averaged flux.

[To be continued...]