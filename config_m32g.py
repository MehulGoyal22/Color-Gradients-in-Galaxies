# --- config_g_forced.py ---

# Input (your g-band, sky-subtracted)
ap_image_file      = "galaxy_g_sky_psfmatch.fits"

# Use the r-band solution's ellipses
ap_process_mode    = "forced image"
ap_forcing_profile = "ap_out/M32_r_psfmatch.prof"

# Background already removed
ap_bkg_mode        = "none"

# Image metadata
ap_pixscale        = 0.4        # arcsec/pixel  <-- set yours
ap_zeropoint       = 24.25611667        # g-band ZP     <-- set yours

# Output
ap_name            = "M32_g_forced_psfmatch"
ap_saveto          = "ap_out"
ap_doplot          = True
