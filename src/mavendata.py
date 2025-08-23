import requests
from copy import deepcopy

from requests import TooManyRedirects
class MavenData:
    MAVEN_STRING="https://search.maven.org/solrsearch/select?q=g:+AND+a:&core=gav&rows=100&wt=json"
    group_id = None
    artifact_id = None
    dependency_data = None
    scope = "provided"

    def __init__(self, gID, aID):
        self.group_id = gID
        self.artifact_id = aID
        self.dependency_data = self.getMavenData()


    def set_scope(self, s:str):
        self.scope = deepcopy(s)

    @property
    def get_scope(self):
        return deepcopy(self.scope)

    def getMavenData(self):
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
        except ConnectionError:
            return "ConnectionError"
        except TimeoutError:
            return  "TimeoutError"
        except TooManyRedirects:
            return "TooManyRedirects"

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

    def dependency_string(self, version:str):
        dep_string = f"<dependency>\n\t<groupId>{self.group_id}</groupId>\n\t<artifactId>{self.artifact_id}</artifactId>\n\t<version>{version}+</version>"
        if self.scope is not None:
            if self.scope!="compile":
                dep_string+="\n\t<scope>"+self.scope+"</scope>\n"
        if self.scope == "compile":
            dep_string+="\n"
        return dep_string+"</dependency>"

def main():
    test = MavenData("org.talend.sdk.component", "component-api")
    print(test.get_version_data())
    print(test.dependency_string("10.57.0"))
    test.scope = "compile"
    print()
    print(test.dependency_string('10.57.0'))

if __name__ == "__main__":
    main()