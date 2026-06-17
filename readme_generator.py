import os

def main():
    project_name = input('Project name: ').strip()
    description = input('Project description: ').strip()
    author = input('Author name: ').strip()

    readme_contents = f'''# {project_name}\n\n## Description\n{description}\n\n---\n\n*Author: {author}*'''
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_contents)
    print('README.md generated.')

if __name__ == '__main__':
    main()
