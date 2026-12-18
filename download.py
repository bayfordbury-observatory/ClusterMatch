import os
import sys
 
import requests
from astropy.io import fits
 
# read the filename from the arguments
filename = sys.argv[1]
 
# Open the fits file header data unit
hdul = fits.open(filename)
 
try:
    # Extract Right ascension of centre of the image
    RA = float(hdul[0].header["CRVAL1"])
    print("RA: " + str(RA))
 
    # Extract declination of centre of the image
    DEC = float(hdul[0].header["CRVAL2"])
    print("DEC: " + str(DEC))
except:
    print(
        "Error: Could not find CRVAL1 or CRVAL2 in FITS header. This likely means the image has not been plate-solved."
    )
    print(
        "See https://observatory.herts.ac.uk/wiki/Plate_Solving for help with plate-solving images."
    )
    quit()
 
 
# original postData
postData = {
    "-source": "I/322A/out",
    "-out.max": "10000",
    "-out.form": "| -Separated-Values",
    "-oc.form": "dec",
    "-c": f"{RA:f} {DEC:f}",
    "-c.eq": "J2000",
#    "-c.r": "1",       #defines radius
#    "-c.u": "deg",     #defines radius units
    "-c.bm": "30x20",   #defines box in arcmins
    "-c.geom": "b",
    "-out.src": "I/322A/out",
    "-out.orig": "standard",
    "-out": "RAJ2000, DEJ2000, Vmag, Bmag",
    "Bmag": ">0",
    "Vmag": ">0",
}
 
# Request web query
print("Downloading UCAC4 data, please wait...")
 
r = requests.get(
    "http://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=postData
)
 
print("Writing to file: " + os.path.splitext(filename)[0] + "-UCAC4.tbl")
 
# write the return data to file
with open(os.path.splitext(filename)[0] + "-UCAC4.tbl", "wb") as s:
    s.write(r.content)
print("Done")