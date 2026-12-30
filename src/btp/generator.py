import csv
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates", "html")

CONTENT_PLACEHOLDER_PATTERN = r'( *)6d22df52e252.*?content.*?6d22df52e252'
WORK_PLACEHOLDER_PATTERN = r'( *)6d22df52e252.*?works.*?6d22df52e252'
WORK_HREF_PLACEHOLDER_PATTERN = r'6d22df52e252\s+href\s+6d22df52e252'
WORK_SRC_PLACEHOLDER_PATTERN = r'6d22df52e252\s+src\s+6d22df52e252'

class Generator:
    def __init__(self, website_base_dir, works_csv_path):
        self.output_dir = os.path.join(website_base_dir, "static", "html")
        self.works_csv_path = works_csv_path

    def generate(self):
        with open(os.path.join(TEMPLATES_DIR, "base.html"), "r") as f:
            base_html_content = f.read()
        with open(os.path.join(TEMPLATES_DIR, "gallery.html"), "r") as f:
            gallery_fragment_content = f.read()
        with open(os.path.join(TEMPLATES_DIR, "gallery_link_to_work.html"), "r") as f:
            work_link_fragment_content = f.read()
        with open(os.path.join(TEMPLATES_DIR, "work.html"), "r") as f:
            work_fragment_content = f.read()

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        gallery_output_path = os.path.join(self.output_dir, "gallery.html")

        gallery_html_content = base_html_content
        # Insert the gallery fragment into the base HTML content.
        gallery_html_content = re.sub(
            CONTENT_PLACEHOLDER_PATTERN,
            lambda match: (
                match.group(1) 
                + match.group(1).join(
                    gallery_fragment_content.splitlines(keepends=True))
            ),
            gallery_html_content,
        )

        # Read work information from the CSV file and generate work fragments.
        with open(self.works_csv_path, newline='') as f:
            reader = csv.DictReader(f, delimiter=';')

            def sub_fn(match):
                result = ''
                for d in reader:
                    id_ = d['id']
                    filename = d['filename']
                    filename_base, filename_suffix = os.path.splitext(filename)
                    filename_thumbnail = filename_base + "_tn" + filename_suffix
                    work_fragment_content_processed = work_link_fragment_content
                    work_fragment_content_processed = re.sub(
                        WORK_HREF_PLACEHOLDER_PATTERN,
                        f'/static/html/works/{id_}.html',
                        work_fragment_content_processed,
                    )
                    work_fragment_content_processed = re.sub(
                        WORK_SRC_PLACEHOLDER_PATTERN,
                        f'/static/img/works/thumbnails/{filename_thumbnail}',
                        work_fragment_content_processed,
                    )
                    result += (
                        match.group(1) 
                        + match.group(1).join(
                            work_fragment_content_processed.splitlines(keepends=True))
                        + '\n'
                    )
                return result
            
            gallery_html_content = re.sub(
                WORK_PLACEHOLDER_PATTERN,
                sub_fn,
                gallery_html_content
            )

        with open(gallery_output_path, "w") as f:
            f.write(gallery_html_content)
            print(f"Generated {gallery_output_path}")

        os.makedirs(os.path.join(self.output_dir, "works"))
        
        with open(self.works_csv_path, newline='') as f:
            reader = csv.DictReader(f, delimiter=';')
            for d in reader:
                work_html_content = base_html_content

                def sub_fn(match):
                    return match.group(0)

                work_html_content = re.sub(
                    WORK_SRC_PLACEHOLDER_PATTERN,
                    sub_fn,
                    work_html_content,
                )

                work_output_path = os.path.join(self.output_dir, "works", f"{d['id']}.html")

                with open(work_output_path, "w") as f:
                    f.write(work_html_content)
                    print(f"Generated {work_output_path}")