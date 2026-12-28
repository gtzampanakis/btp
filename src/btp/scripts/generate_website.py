import argparse

import btp.generator

def main():
    parser = argparse.ArgumentParser(
        description = 'Generate the website',
    )
    parser.add_argument('website_base_dir', help='Base directory of the website')
    parser.add_argument('works_csv_path', help='Path to the CSV file containing work information')
    args = parser.parse_args()

    generator_instance = btp.generator.Generator(args.website_base_dir, args.works_csv_path)
    generator_instance.generate()

if __name__ == '__main__':
    main()