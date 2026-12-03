import json, urllib.parse
S = [
("Python",["python"],"Programming"),("Java",["java"],"Programming"),("JavaScript",["javascript","js","es6"],"Programming"),
("TypeScript",["typescript"],"Programming"),("C",["c language","c programming"],"Programming"),("C++",["c++","cpp"],"Programming"),
("C#",["c#","csharp"],"Programming"),("Go",["golang"],"Programming"),("Rust",["rust"],"Programming"),("R",["r programming","r language"],"Programming"),
("Kotlin",["kotlin"],"Programming"),("Swift",["swift"],"Programming"),("PHP",["php"],"Programming"),
("HTML",["html","html5"],"Web"),("CSS",["css","css3"],"Web"),("React",["react","reactjs","react.js"],"Web"),("Angular",["angular"],"Web"),
("Vue",["vue","vuejs","vue.js"],"Web"),("Node.js",["node.js","nodejs","node"],"Web"),("Express",["express","express.js"],"Web"),
("Flask",["flask"],"Web"),("Django",["django"],"Web"),("FastAPI",["fastapi"],"Web"),("Spring Boot",["spring boot","spring"],"Web"),
("REST API",["rest","rest api","restful","restful api"],"Web"),("GraphQL",["graphql"],"Web"),("Tailwind CSS",["tailwind"],"Web"),("Bootstrap",["bootstrap"],"Web"),
("SQL",["sql"],"Data"),("MySQL",["mysql"],"Data"),("PostgreSQL",["postgresql","postgres"],"Data"),("MongoDB",["mongodb","mongo"],"Data"),
("Redis",["redis"],"Data"),("Pandas",["pandas"],"Data"),("NumPy",["numpy"],"Data"),("Matplotlib",["matplotlib"],"Data"),
("Tableau",["tableau"],"Data"),("Power BI",["power bi","powerbi"],"Data"),("Excel",["excel","ms excel"],"Data"),
("Data Analysis",["data analysis","data analytics"],"Data"),("Data Visualization",["data visualization","data visualisation"],"Data"),
("Statistics",["statistics","statistical"],"Data"),
("Machine Learning",["machine learning","ml"],"AI"),("Deep Learning",["deep learning"],"AI"),("NLP",["nlp","natural language processing"],"AI"),
("TensorFlow",["tensorflow"],"AI"),("PyTorch",["pytorch"],"AI"),("Scikit-learn",["scikit-learn","sklearn","scikit learn"],"AI"),
("Computer Vision",["computer vision","opencv"],"AI"),
("Git",["git"],"Tools"),("GitHub",["github"],"Tools"),("Docker",["docker"],"Tools"),("Kubernetes",["kubernetes","k8s"],"Tools"),
("Linux",["linux","unix"],"Tools"),("CI/CD",["ci/cd","cicd","continuous integration"],"Tools"),("Jira",["jira"],"Tools"),("Postman",["postman"],"Tools"),
("AWS",["aws","amazon web services"],"Cloud"),("Azure",["azure"],"Cloud"),("GCP",["gcp","google cloud"],"Cloud"),
("Data Structures",["data structures","dsa"],"CS Basics"),("Algorithms",["algorithms"],"CS Basics"),("OOP",["oop","object oriented","object-oriented"],"CS Basics"),
("Operating Systems",["operating systems"],"CS Basics"),("Computer Networks",["computer networks","networking"],"CS Basics"),
("DBMS",["dbms","database management"],"CS Basics"),("System Design",["system design"],"CS Basics"),
("Agile",["agile","scrum"],"Soft Skills"),("Communication",["communication"],"Soft Skills"),("Teamwork",["teamwork","team player","collaboration"],"Soft Skills"),
("Problem Solving",["problem solving","problem-solving"],"Soft Skills"),("Leadership",["leadership"],"Soft Skills"),
("Testing",["unit testing","testing","pytest","junit"],"Tools"),("Cybersecurity",["cybersecurity","cyber security","security"],"Tools"),
("Figma",["figma"],"Design"),("UI/UX",["ui/ux","ux","user experience"],"Design"),
]
CUR = {"Python":"https://www.freecodecamp.org/learn/scientific-computing-with-python/",
"JavaScript":"https://javascript.info/","HTML":"https://developer.mozilla.org/en-US/docs/Learn/HTML",
"CSS":"https://developer.mozilla.org/en-US/docs/Learn/CSS","SQL":"https://www.w3schools.com/sql/",
"Git":"https://git-scm.com/book/en/v2","React":"https://react.dev/learn","Docker":"https://docs.docker.com/get-started/",
"Flask":"https://flask.palletsprojects.com/en/stable/tutorial/","Django":"https://docs.djangoproject.com/en/stable/intro/tutorial01/",
"Pandas":"https://pandas.pydata.org/docs/user_guide/10min.html","Machine Learning":"https://www.coursera.org/specializations/machine-learning-introduction",
"Data Structures":"https://www.geeksforgeeks.org/data-structures/","Algorithms":"https://www.geeksforgeeks.org/fundamentals-of-algorithms/",
"Node.js":"https://nodejs.org/en/learn","TypeScript":"https://www.typescriptlang.org/docs/handbook/intro.html",
"Linux":"https://linuxjourney.com/","Kubernetes":"https://kubernetes.io/docs/tutorials/kubernetes-basics/"}
out=[]
for n,a,c in S:
    q=urllib.parse.quote_plus(n+" tutorial for beginners")
    out.append({"name":n,"aliases":a,"category":c,"url":CUR.get(n,"https://www.youtube.com/results?search_query="+q)})
json.dump(out,open("docs/skills.json","w"),indent=1)
print(len(out),"skills")
