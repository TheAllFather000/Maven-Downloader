import requests
from copy import deepcopy

from requests import TooManyRedirects
class MavenData:
    MAVEN_STRING="https://search.maven.org/solrsearch/select?q=g:+AND+a:&core=gav&rows=100&wt=json"
    group_id = None
    artifact_id = None
    version = None
    dependency_data = None
    artifact_type = None
    scope = "provided"

    def __init__(self, gID, aID):
        self.group_id = gID
        self.artifact_id = aID
        
        self.dependency_data = self.get_maven_data()

    def __init__(self, gID, aID, v):
        self.group_id = gID
        self.artifact_id = aID
        self.version =v
        self.dependency_data = self.get_maven_data()
    def set_scope(self, s:str):
        self.scope = deepcopy(s)

    def set_artifact_type(self,t):
        self.artifact_type = deepcopy(t)
    @property
    def get_artifact_type(self):
        return deepcopy(self.artifact_type)

    @property
    def get_scope(self):
        return deepcopy(self.scope)

    def get_maven_data(self):
        data_string = deepcopy(self.MAVEN_STRING)
        data_string = data_string.replace("g:", f"g:{self.group_id}")
        data_string = data_string.replace("a:", f"a:{self.artifact_id}")
        print(data_string)
        try:
            request = requests.get(data_string)
            if request.status_code==200:
                data = request.json()
                return data
            else:
                return None
        except ConnectionError as e:
            return "ConnectionError {e}"
        except TimeoutError:
            return  "TimeoutError {e}"
        except TooManyRedirects:
            return "TooManyRedirects {e} "

    def get_version_data(self):
        version_array = []
        if 'response' in self.dependency_data:
            response = self.dependency_data['response']
            if 'docs' in response:
                response = response['docs']
            for i in response:
                version_array.append(i["v"])
        return version_array

    def get_tag(self):
        pass

    def dependency_string(self):

        if self.artifact_type is None:
            dep_string = f"\t<dependency>\n\t\t<groupId>{self.group_id}</groupId>\n\t\t<artifactId>{self.artifact_id}</artifactId>\n\t\t<version>{self.version}</version>"
            if self.scope is not None:
                if self.scope!="compile":
                    dep_string+="\n\t<scope>"+self.scope+"</scope>\n"
            if self.scope == "compile":
                dep_string+="\n"
            return dep_string+"</dependency>"
        
        else:
            dep_string = f"\t<dependency>\n\t\t<groupId>{self.group_id}</groupId>\n\t\t<artifactId>{self.artifact_id}</artifactId>\n\t\t<version>{self.version}</version>"
            if self.scope is not None:
                if self.scope != "compile":
                    dep_string += "\n\t\t<scope>" + self.scope + "</scope>\n"
            if self.scope == "compile":
                dep_string += "\n"
            return dep_string + "</dependency>"
    def dependency_string(self):

        if self.artifact_type is None:
            dep_string = f"\t<dependency>\n\t\t<groupId>{self.group_id}</groupId>\n\t\t<artifactId>{self.artifact_id}</artifactId>\n\t\t<version>{self.version}</version>"
            if self.scope is not None:
                if self.scope!="compile":
                    dep_string+="\n\t\t<scope>"+self.scope+"</scope>\n"
            if self.scope == "compile":
                dep_string+="\n"
            return dep_string+"\t"+"</dependency>"
        else:
            dep_string = f"\t<dependency>\n\t\t<groupId>{self.group_id}</groupId>\n\t\t<artifactId>{self.artifact_id}</artifactId>\n\t\t<version>{self.version}+</version>"
            if self.scope is not None:
                if self.scope != "compile":
                    dep_string += "\n\t\t<scope>" + self.scope + "</scope>\n"
            if self.scope == "compile":
                dep_string += "\n"
            return dep_string +"\t"+ "</dependency>"
def main():
    test = MavenData("org.apache.maven", "maven-plugin-api", "4.0.0-rc-5")
    print(test.get_version_data())
    test.scope = "compile"
    test.artifact_type="jar"
    print()
    print(test.dependency_string())

if __name__ == "__main__":
    main()