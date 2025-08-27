# DNSchecker
### Automated DNS Lookup tool for tracking live IP directions


Short python script that I wrote and found useful when developing my Lazy Trading app. After updating DNS records for a domain like CNAME or A, I had to check to make sure that when accepted they still went to the same VPS. All thats needed for personal use is to update the values of **FREQUENCY_IN_SECONDS** with what ever you perfer and **SERVER** to your domain name that you want to look up. The script will check every interval and return the IP address of your nslookup query. 



