#!/usr/bin/env python3

import dns.resolver
import argparse
from datetime import datetime
from database import connect


parser = argparse.ArgumentParser()

parser.add_argument(
    "--domain",
    required=True
)


args = parser.parse_args()


domain=args.domain


record_types=[
    "A",
    "MX",
    "NS",
    "TXT"
]


conn = connect()
cur = conn.cursor()



for rtype in record_types:


    print(f"\n[{rtype} Records]")


    try:

        answers = dns.resolver.resolve(
            domain,
            rtype
        )


        for answer in answers:


            value=str(answer)


            print(value)



            cur.execute("""
            INSERT INTO dns
            (
            timestamp,
            domain,
            record_type,
            value
            )
            VALUES (?,?,?,?)
            """,
            (
                datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
                ),
                domain,
                rtype,
                value
            ))


    except Exception:

        print(
            "No records found"
        )



conn.commit()
conn.close()


print("\n[+] DNS Data Saved To Database")
