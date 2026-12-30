"""Configure Lombok in generated 4.3.2 projects, including reactor modules."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

MAVEN = "http://maven.apache.org/POM/4.0.0"
ET.register_namespace("", MAVEN)
ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")
NS = {"": MAVEN}
LOMBOK = "1.18.42"


def child(parent, name):
    tag = f"{{{MAVEN}}}{name}"
    existing = parent.find(tag)
    return existing if existing is not None else ET.SubElement(parent, tag)


def prepare(pom):
    tree = ET.parse(pom, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))
    project = tree.getroot()
    lombok = project.find("dependencies/dependency[groupId='org.projectlombok'][artifactId='lombok']", NS)
    if lombok is None:
        return

    # The Web parent imports a BOM; overriding a Boot parent property alone is not sufficient.
    child(lombok, "version").text = LOMBOK
    plugins = project.find("build/plugins", NS)
    compiler = plugins.find("plugin[artifactId='maven-compiler-plugin']", NS)
    if compiler is None:
        compiler = ET.SubElement(plugins, f"{{{MAVEN}}}plugin")
        child(compiler, "artifactId").text = "maven-compiler-plugin"
    paths = child(child(compiler, "configuration"), "annotationProcessorPaths")
    processor = paths.find("path[artifactId='lombok']", NS)
    if processor is None:
        processor = ET.SubElement(paths, f"{{{MAVEN}}}path")
        child(processor, "groupId").text = "org.projectlombok"
        child(processor, "artifactId").text = "lombok"
    child(processor, "version").text = LOMBOK
    ET.indent(tree, space="    ")
    tree.write(pom, encoding="utf-8", xml_declaration=True)
    print(f"{pom}: Lombok {LOMBOK}")


if __name__ == "__main__":
    for name in sys.argv[1:]:
        prepare(Path(name))
