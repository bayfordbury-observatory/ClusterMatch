# ClusterMatch

## **Introduction**

Pre-requisites: Python >=3.7, Astropy, Numpy, Matplotlib <br>
To install pre-requisite package requirements in Spyder on your own device, in the Spyder console command line type: <br>`conda install astropy numpy matplotlib` <br>
This can take a few minutes and not appear to be doing anything, be patient. <br>
On UH computers astropy numpy matplotlib packages should already be installed.

The steps below assume you are using the Spyder console to run commands (Method 1). <br>However, in Spyder, instead of running programs though the console, you can also open the code and then you can add parameters (e.g. input and output file names) by clicking Run>Configuration per file (Method 2). Then enter the parameters (described below in < > brackets, but do not include the script name itself) into the "Command line options" box in the "General Settings" section (be careful NOT to use the "Command line options" box in the "Console" section higher up).

Images will need to be plate-solved for these scripts (and APT) to run successfully (for guidance see Bayfordbury Wiki page on [Plate Solving](https://observatory.herts.ac.uk/wiki/Plate_Solving)). 

On the LRC computers, APT can be found at `C:\Portables\APT_v3.1.0\APT.jar`.

You can download ClusterMatch from the [releases page.](https://github.com/bayfordbury-observatory/ClusterMatch/releases) Please send us any feedback or suggestions!

> **IMPORTANT: Due to reoccurring issues (in Spyder) with reading in file names with spaces and therefore needing "quotation marks" around them, it is STRONGLY recommended you rename your files so they have no spaces, replace any spaces with dashes - or underscores _**

You can also run these programs in any python environment, but assumes you understand how to do that and giving detailed instructions for IDEs other than Spyder is outside the scope of these instructions.

### **Step 1 - Program: download.py**

Purpose: Downloads the UCAC4 catalogue stars from VizieR covering the area around an input file.
<br>Parameters: 
- input <.fits file>. If your files have spaces, don't forget to enclose the entire path in "double quotes" (not recommended, recommend renaming files to have no spaces).

<br>In the Spyder console command line type: `run download.py <.fits file>`
  
E.g. `In [1]: run download.py NGC457_B_15s_B2_T3_72939.fit`

An output file (.tbl) is written to your directory. E.g. NGC457_V_20s_B2_T5_72163-UCAC4.tbl

### **Step 2 - Program: match-zp.py**

Purpose: For each filter (V and B), matches stars in the image using the APT source list -inst-mags.csv file to the downloaded UCAC4 catalogue stars, and estimates the zero point. Read about zero point on the Bayfordbury Wiki page [Zero Point and Calibrating Magnitudes](https://observatory.herts.ac.uk/wiki/Zero_Point_and_Calibrating_Magnitudes) <br>
Parameters: 
- input <UCAC4.tbl file> e.g. `ngc457_V_15s_B2_T3_72941-UCAC4.tbl`
- input <APT -inst-mags.csv file> e.g. `clustername-filter-inst-mags.csv`
- output <.csv file> file name of your choice for the resulting calibrated magnitudes e.g. `clustername-filter-cal-mags.csv`
- input <filter (V or B)>

<br>In the Spyder console command line type: `run match-zp.py <UCAC4.tbl file> <APT -inst-mags.csv file> <output .csv file> <filter (V or B)>`
  
E.g. `In [1]: run match-zp.py ngc457_V_15s_B2_T3_72941-UCAC4.tbl NGC457-V-inst-mags.csv NGC457-V-cal-mags.csv V`
  
and for the B filter `In [1]: run match-zp.py ngc457_B_15s_B2_T3_72941-UCAC4.tbl NGC457-B-inst-mags.csv NGC457-B-cal-mags.csv B`
  
### **Step 3 - Program: match-bv.py**

Purpose: Matches the stars from the B and V files, and calculate B-V colour:
Parameters:
- input <B -cal-mags.csv file> e.g. `NGC457-B-cal-mags.csv`
- input <V -cal-mags.csv file> e.g. `NGC457-V-cal-mags.csv`
- output <.csv file> file name of your choice for the resulting B-V colour e.g. `NGC457-BV.csv`
  
<br>In the Spyder console command line type: `match-bv.py <B -cal-mags.csv file> <V -cal-mags.csv file> <output. csv file>`

E.g. `In [1]: run match-bv.py NGC457-B-cal-mags.csv NGC457-V-cal-mags.csv NGC457-BV.csv`

An output file (.csv) is written to your directory. E.g. NGC457-BV.csv
  
### **Step 4 - Program: plot.py**

The B-V colour .csv file can also be opened in Excel or other software to plot the results.

Purpose: Makes and displays a basic plot of B-V colours against apparent V magnitudes to create an HR diagram
Parameters:
- input <BV.csv file> e.g. `NGC457-BV.csv`
  
<br>In the Spyder console command line type: `plot.py <BV .csv file>`
    
E.g. `In [1]: run plot.py NGC457-BV.csv`
