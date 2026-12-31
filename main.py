import argparse
import logging
from hosts import verify_hosts
argumento = argparse.ArgumentParser()

argumento.add_argument(
    "--network",
    help="Usuario coloca a rede",
    required=False
)

args = argumento.parse_args()

network = args.network

verify_hosts(network)
