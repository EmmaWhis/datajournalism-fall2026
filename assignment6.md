# Published Datawrapper charts
Education: https://datawrapper.dwcdn.net/DwAXp/1/ 
Business: https://datawrapper.dwcdn.net/NyjPd/1/ 
Housing: https://datawrapper.dwcdn.net/vjrkU/1/ 

# Flow Chart

Download data -> Download python -> create folder containing DC Council data csv and TextEdit file containing Python script -> ask Codex to create a Python script that will make 3 chart based on csv file -> It sorts the bills based on column categories -> Tell Codex to create a line that will keep your sections in order and labeled -> Repeating sections: consistent order of status in charts, byline, notes, and source credit -> API key is use when asking Terminal to run your script and create the charts in Datawrapper -> After inputting API key you can find the charts in your Datawrapper and make sure they look how you want them to

# Check the chart counts
I check chart counts by using a formula for each section. Housing: =COUNTIFS(B2:B478,"Under Council Review",C2:C478,"TRUE") , business: =COUNTIFS(B2:B478,"Under Council Review",E2:E478,"TRUE") , Education: =COUNTIFS(B2:B478,"Under Council Review",D2:D478,"TRUE")

# AI Disclosure
I used Codex to troubleshoot coding errors, learn how to download software, create formula to check chart counts, and to build the Python code. All chart titles, descriptions, and writing are my own.
