# --- config_i_forced.py ---

# Input (your i-band, sky-subtracted)
ap_image_file      = "m32_i_sky.fits"

# Use the r-band solution's ellipses
ap_process_mode    = "forced image"
ap_forcing_profile = "ap_out/M32_r.prof"

# Background already removed
ap_bkg_mode        = "none"

# Image metadata
ap_pixscale        = 0.4        # arcsec/pixel  <-- set yours
ap_zeropoint       = 23.18099        # i-band ZP     <-- set yours

# Output
ap_name            = "M32_i_forced"
ap_saveto          = "ap_out"
ap_doplot          = True
