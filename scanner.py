import nmap
import requests

scanner = nmap.PortScanner()

target = input("Enter Target IP or Website: ")

print("\nScanning...")

scanner.scan(target, arguments='-sV')

for host in scanner.all_hosts():
    print(f"\nHost: {host}")

    for proto in scanner[host].all_protocols():

        ports = scanner[host][proto].keys()

        for port in ports:

            service = scanner[host][proto][port]['name']
            version = scanner[host][proto][port]['product']

            print(f"\nPort : {port}")
            print(f"Service : {service}")
            print(f"Version : {version}")

            keyword = version if version else service

            try:
                url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={keyword}"

                response = requests.get(url)

                data = response.json()

                total = data.get("totalResults", 0)

                print("Possible CVEs :", total)

            except:
                print("Unable to fetch CVE information.")