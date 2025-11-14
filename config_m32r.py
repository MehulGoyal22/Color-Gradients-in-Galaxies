# --- config_r.py ---

# Input image (sky-subtracted)
ap_image_file   = "/home/mehul/galPhoto/galaxy_r_sky_psfmatch.fits"

# Processing mode
ap_process_mode = "image"      # "standard" for a single band, "forced" for multi-band later
#ap_bkg_mode     = "none"          # because you've already subtracted the background

# Image metadata
ap_pixscale     = 0.4           # arcsec/pixel (set to your instrument)
ap_zeropoint    = 24.19885833            # photometric zeropoint

# Output control
ap_name         = "M32_r_psfmatch"    # identifier used in output filenames
ap_saveto       = "/home/mehul/galPhoto/ap_out"      # folder for results
ap_doplot       = True            # produce diagnostic plots
