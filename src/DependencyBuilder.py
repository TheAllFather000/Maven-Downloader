from mavendata import *
class DependencyBuilder:

    project_definition:str=("<project xmlns=\"http://maven.apache.org/POM/4.0.0\" xmlns:xsi=\"http://www.w3.org/2001/XMLSchema-instance\""
                        " xsi:schemaLocation=\"http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd\">"+"\n\t"
                        "\t<modelVersion>4.0.0</modelVersion>\n"
                        " \t<groupId></groupId>\n"
                        " \t<artifactId></artifactId>\n"
                        " \t<version></version>\n"
                        " \t<properties>\n"
		                "\t\t<project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>"
		                "\n\t\t<maven.compiler.source>1.8</maven.compiler.source>"
		                "\n\t\t<maven.compiler.target>1.8</maven.compiler.target>"
	                    "\n</properties>\n"
                        "<dependencies>"
                        )


    version:float = None
    groupID:str=None
    artifactId:str=None
    dependencies=None

    def __init__(self, artifactId, groupId, version):
        self.groupID = groupId
        self.artifactId = artifactId
        self.version = version
        self.dependencies = []

    def add_new_dependency(self, dependency:MavenData):
        self.dependencies.append(dependency)
    def remove_dependency(self, groupID:str):
        for i in self.dependencies:
            if i.groupID == groupID:
                self.dependencies.remove(i)
                break
    def remove_dependency(self, dependency:MavenData):
        for i in self.dependencies:
            if i.groupID == dependency.group_id and i.artifact_id == dependency.artifact_id:
                self.dependencies.remove(i)
                break
    def add_new_dependency(self, groupID:str, artifactID:str, version:str):
        m = MavenData(groupID, artifactID, version)
        self.dependencies.append(m)
    
    def write_to_pom(self, path:str):
        global project_definition
        tempstring:str = ""
        tempstring = deepcopy(self.project_definition)
        tempstring= tempstring.replace("<groupId>", "<groupId>"+self.groupID)
        tempstring =tempstring.replace("<artifactId>", "<artifactId>"+self.artifactId)
        tempstring = tempstring.replace("<version>", "<version>"+self.version)
        print(tempstring)
        dependencySTR = "\n"
        try:
            for i in self.dependencies:
                dependencySTR += i.dependency_string()+"\n"
                print(dependencySTR)
            tempstring+= dependencySTR
            tempstring+="</dependencies>\n</project>"
            pom_file = open(path+"\pom.xml", "w")
            pom_file.write(tempstring)
            pom_file.close()
        except:
            print("error")
        
        
def main():
    m = DependencyBuilder("org.apache.maven", "maven-plugin-api","4.0.0-rc-5")
    m.add_new_dependency('dev.langchain4j', 'langchain4j', '1.9.0')
    m.add_new_dependency('dev.langchain4j', 'langchain4j', '1.9.0')
    m.write_to_pom("C:/Users/Ibrah/OneDrive/Documents/Projects/Maven-Downloader/src")
    


if __name__ == "__main__":
    main()

