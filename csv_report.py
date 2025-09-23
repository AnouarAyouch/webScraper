import csv

def write_csv_report(filename, data):
    fieldnames = ['URL', 'H1', 'First Paragraph', 'Outgoing Links', 'Images']

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        
        for page in data.values():
            writer.writerow({
                'URL': page['url'],
                'H1': page['h1'] if page['h1'] else '',
                'First Paragraph': page['first_paragraph'] if page['first_paragraph'] else '',
                'Outgoing Links': len(page['outgoing_links']),
                'Images': len(page['images'])
            })
