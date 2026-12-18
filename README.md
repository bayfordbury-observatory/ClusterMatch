# ClusterMatch

### **Introduction**

**Pre-requisites:** Spyder (Python version >=3.7), Astropy, Numpy, Matplotlib <br>
<br>To install pre-requisite package requirements in Spyder on your own device, in the Spyder console command line type: <br>`conda install astropy numpy matplotlib` <br>
This can take a few minutes and not appear to be doing anything, be patient. <br>
On UH computers the packages astropy, numpy and matplotlib should already be installed.

The steps below assume you are using the Spyder console to run commands (Method 1). <br>However, in Spyder, instead of running programs though the console, you can also open the code and then you can add parameters (e.g. input and output file names) by clicking Run>Configuration per file (Method 2). Then enter the parameters (described below in < > brackets, but do not include the script name itself, e.g. omit `download.py`) into the "Command line options" box in the "General Settings" section (be careful NOT to use the "Command line options" box in the "Console" section higher up).

Images will need to be plate-solved for these scripts (and APT) to run successfully (for guidance see Bayfordbury Wiki page on [Plate Solving](https://observatory.herts.ac.uk/wiki/Plate_Solving)). 

On the LRC computers, APT can be found at `C:\Portables\APT_v3.1.0\APT.jar` (2026-27).

<br><br>
### **Step 0 - Setup working environment**
- Download ClusterMatch from the [releases page.](https://github.com/bayfordbury-observatory/ClusterMatch/releases) to a folder (directory) location of your choice, and make note of it.
  - Go to the location and unzip/decompress the folder (right click the zip folder > "Extract All...", you can then delete the .zip folder if you want). Once unzipped, you might find it is nested within two folders of the same name, you can move the files from the second nested folder into the first and delete the second one to remove an extra layer of folders.
- In the Spyder console, use the `cd` command to change the working location to the location of your ClusterMatch code. <br>E.g. `cd "C:\Users\Sam\Documents\University\First Year\PU\Practical\ClusterMatch-1.1"`
  - You can check your present working directory with the command `pwd`
- Make a copy of your B and V .fits files that you are using for analysis and put them in the folder with the python programs, e.g. folder named ClusterMatch-1.1.
  - This removes the need to point to the files from another path, but you can do this if you prefer.
  - You can list the files in a directory with the command `ls` (this is a lowercase L (`l`), _not_ numeral one (`1`), followed by a lowercase S).

If you have any issues with these instructions or the code, please send us any questions, feedback or suggestions!<br>

> **IMPORTANT: Due to reoccurring issues (in Spyder) with reading in file names with spaces and therefore needing "quotation marks" around them, it is STRONGLY recommended you rename your files so they have no spaces, replace any spaces with dashes - or underscores _**

<br>Note: You can also run these programs in any python environment, but assumes you understand how to do that and giving detailed instructions for IDEs other than Spyder is outside the scope of these instructions.
<br><br>
### **Step 1 - Program: download.py**

Purpose: Downloads RA, DEC, Bmag, Vmag information from the [UCAC4 star catalogue](https://scixplorer.org/abs/2013AJ....145...44Z/abstract) from [VizieR](https://vizier.cfa.harvard.edu/viz-bin/VizieR) covering the field of view around an input file.
<br>Parameters: 
- input <.fits file>. If your files have spaces, don't forget to enclose the entire path in "double quotes" (not recommended, recommend renaming files to have no spaces).

<br>In the Spyder console command line type: `run download.py <.fits file>`
  
E.g. `In [1]: run download.py NGC457_V_20s_B2_T5_72163.fit`

An output file (.tbl) is written to your directory. E.g. NGC457_V_20s_B2_T5_72163-UCAC4.tbl
<br><br>
### **Step 2 - Program: match-zp.py**

Purpose: For each filter (V and B), matches stars in the image using the APT source list -inst-mags.csv file to the downloaded UCAC4 catalogue stars, and estimates the zero point. Read about zero point on the Bayfordbury Wiki page [Zero Point and Calibrating Magnitudes](https://observatory.herts.ac.uk/wiki/Zero_Point_and_Calibrating_Magnitudes) <br>
Parameters: 
- input <UCAC4.tbl file> e.g. `NGC457_V_15s_B2_T3_72941-UCAC4.tbl`
- input <APT -inst-mags.csv file> e.g. `clustername-filter-inst-mags.csv`
- output <.csv file> file name of your choice for the resulting calibrated magnitudes e.g. `clustername-filter-cal-mags.csv`
- input <filter (V or B)>

<br>In the Spyder console command line type: `run match-zp.py <UCAC4.tbl file> <APT -inst-mags.csv file> <output .csv file> <filter (V or B)>`
  
E.g. `In [1]: run match-zp.py NGC457_V_15s_B2_T3_72941-UCAC4.tbl NGC457-V-inst-mags.csv NGC457-V-cal-mags.csv V`
  
and for the B filter `In [1]: run match-zp.py NGC457_B_15s_B2_T3_72939-UCAC4.tbl NGC457-B-inst-mags.csv NGC457-B-cal-mags.csv B`
<br><br>
### **Step 3 - Program: match-bv.py**

Purpose: Matches the stars from the B and V files, and calculates B-V colour:
Parameters:
- input <B -cal-mags.csv file> e.g. `NGC457-B-cal-mags.csv`
- input <V -cal-mags.csv file> e.g. `NGC457-V-cal-mags.csv`
- output <.csv file> file name of your choice for the resulting B-V colour e.g. `NGC457-BV.csv`
  
<br>In the Spyder console command line type: `match-bv.py <B -cal-mags.csv file> <V -cal-mags.csv file> <output. csv file>`

E.g. `In [1]: run match-bv.py NGC457-B-cal-mags.csv NGC457-V-cal-mags.csv NGC457-BV.csv`

An output file (.csv) is written to your directory. E.g. NGC457-BV.csv
<br><br>  
### **Step 4 - Program: plot.py**

The B-V colour .csv file can also be opened in Excel or other software to plot the results.

Purpose: Makes and displays a basic plot of B-V colours against apparent V magnitudes to create an HR diagram
Parameters:
- input <BV.csv file> e.g. `NGC457-BV.csv`
  
<br>In the Spyder console command line type: `plot.py <BV.csv file>`
    
E.g. `In [1]: run plot.py NGC457-BV.csv`
