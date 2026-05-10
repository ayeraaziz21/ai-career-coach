# ml/roadmap_generator.py

SKILL_ROADMAP = {
    "Python": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Python basics: syntax, variables, data types, and basic operations",
            "hours_per_week": 10,
            "free_resource": "Python for Everybody — Coursera (Free audit)",
            "milestone": "Write and run your first 'Hello World' program"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn control structures: loops, conditionals, and functions",
            "hours_per_week": 10,
            "free_resource": "Python for Everybody — Coursera (Free audit)",
            "milestone": "Build a simple calculator application"
        }
    ],
    "SQL": [
        {
            "week_label": "Week 1",
            "task_description": "Learn SQL basics: SELECT, FROM, WHERE, and basic queries",
            "hours_per_week": 8,
            "free_resource": "SQL Tutorial — W3Schools (Free)",
            "milestone": "Query a sample database for basic information"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn joins, aggregations, and subqueries",
            "hours_per_week": 8,
            "free_resource": "SQL Tutorial — W3Schools (Free)",
            "milestone": "Create a report with joined tables and aggregations"
        }
    ],
    "Machine Learning": [
        {
            "week_label": "Week 1",
            "task_description": "Understand ML fundamentals: supervised vs unsupervised learning",
            "hours_per_week": 12,
            "free_resource": "ML Crash Course — Google (Free)",
            "milestone": "Explain the difference between regression and classification"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn basic algorithms: linear regression, decision trees",
            "hours_per_week": 12,
            "free_resource": "ML Crash Course — Google (Free)",
            "milestone": "Implement a simple linear regression model"
        }
    ],
    "Deep Learning": [
        {
            "week_label": "Week 1",
            "task_description": "Learn neural networks basics: perceptrons, activation functions",
            "hours_per_week": 15,
            "free_resource": "Deep Learning Specialization — Coursera",
            "milestone": "Build a simple neural network from scratch"
        },
        {
            "week_label": "Week 2",
            "task_description": "Understand backpropagation and optimization",
            "hours_per_week": 15,
            "free_resource": "Deep Learning Specialization — Coursera",
            "milestone": "Train a basic model on a dataset"
        }
    ],
    "TensorFlow": [
        {
            "week_label": "Week 1",
            "task_description": "Install TensorFlow and learn basic tensors and operations",
            "hours_per_week": 10,
            "free_resource": "TensorFlow Developer Certificate — Coursera",
            "milestone": "Create and manipulate tensors"
        },
        {
            "week_label": "Week 2",
            "task_description": "Build and train a simple model with TensorFlow/Keras",
            "hours_per_week": 10,
            "free_resource": "TensorFlow Developer Certificate — Coursera",
            "milestone": "Train a model on MNIST dataset"
        }
    ],
    "PyTorch": [
        {
            "week_label": "Week 1",
            "task_description": "Install PyTorch and learn tensors and autograd",
            "hours_per_week": 10,
            "free_resource": "PyTorch Tutorials — pytorch.org (Free)",
            "milestone": "Perform basic tensor operations"
        },
        {
            "week_label": "Week 2",
            "task_description": "Build neural networks with PyTorch",
            "hours_per_week": 10,
            "free_resource": "PyTorch Tutorials — pytorch.org (Free)",
            "milestone": "Train a simple classifier"
        }
    ],
    "Data Analysis": [
        {
            "week_label": "Week 1",
            "task_description": "Learn data cleaning and exploration techniques",
            "hours_per_week": 10,
            "free_resource": "Data Analysis with Python — freeCodeCamp",
            "milestone": "Clean and explore a dataset"
        },
        {
            "week_label": "Week 2",
            "task_description": "Perform statistical analysis and visualization",
            "hours_per_week": 10,
            "free_resource": "Data Analysis with Python — freeCodeCamp",
            "milestone": "Create visualizations and insights"
        }
    ],
    "Statistics": [
        {
            "week_label": "Week 1",
            "task_description": "Learn descriptive statistics: mean, median, variance",
            "hours_per_week": 8,
            "free_resource": "Statistics with Python — Coursera",
            "milestone": "Calculate statistics for a dataset"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn inferential statistics: hypothesis testing",
            "hours_per_week": 8,
            "free_resource": "Statistics with Python — Coursera",
            "milestone": "Perform a t-test or ANOVA"
        }
    ],
    "Pandas": [
        {
            "week_label": "Week 1",
            "task_description": "Learn DataFrame creation and basic operations",
            "hours_per_week": 8,
            "free_resource": "Pandas Tutorial — Kaggle (Free)",
            "milestone": "Manipulate a DataFrame"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn data merging, grouping, and advanced operations",
            "hours_per_week": 8,
            "free_resource": "Pandas Tutorial — Kaggle (Free)",
            "milestone": "Perform complex data manipulations"
        }
    ],
    "NumPy": [
        {
            "week_label": "Week 1",
            "task_description": "Learn array creation and basic operations",
            "hours_per_week": 6,
            "free_resource": "NumPy Tutorial — W3Schools (Free)",
            "milestone": "Create and manipulate arrays"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced operations: broadcasting, linear algebra",
            "hours_per_week": 6,
            "free_resource": "NumPy Tutorial — W3Schools (Free)",
            "milestone": "Solve linear algebra problems"
        }
    ],
    "Tableau": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Tableau interface and basic visualizations",
            "hours_per_week": 8,
            "free_resource": "Tableau Training — Tableau Public (Free)",
            "milestone": "Create a bar chart and line chart"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn dashboards and advanced features",
            "hours_per_week": 8,
            "free_resource": "Tableau Training — Tableau Public (Free)",
            "milestone": "Build an interactive dashboard"
        }
    ],
    "Power BI": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Power BI basics: data import and modeling",
            "hours_per_week": 8,
            "free_resource": "Power BI Tutorial — Microsoft Learn (Free)",
            "milestone": "Import data and create relationships"
        },
        {
            "week_label": "Week 2",
            "task_description": "Create reports and dashboards",
            "hours_per_week": 8,
            "free_resource": "Power BI Tutorial — Microsoft Learn (Free)",
            "milestone": "Publish a report to Power BI Service"
        }
    ],
    "Excel": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Excel basics: formulas, functions, and formatting",
            "hours_per_week": 6,
            "free_resource": "Excel for Beginners — GCFGlobal (Free)",
            "milestone": "Create a spreadsheet with formulas"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced features: pivot tables, charts",
            "hours_per_week": 6,
            "free_resource": "Excel for Beginners — GCFGlobal (Free)",
            "milestone": "Build a dashboard with charts"
        }
    ],
    "Docker": [
        {
            "week_label": "Week 1",
            "task_description": "Install Docker and learn basic commands",
            "hours_per_week": 8,
            "free_resource": "Docker for Beginners — TechWorld YouTube (Free)",
            "milestone": "Run your first container"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn Dockerfiles and image building",
            "hours_per_week": 8,
            "free_resource": "Docker for Beginners — TechWorld YouTube (Free)",
            "milestone": "Build and push a custom image"
        }
    ],
    "Kubernetes": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Kubernetes basics: pods, services, deployments",
            "hours_per_week": 10,
            "free_resource": "Kubernetes Tutorial — freeCodeCamp (Free)",
            "milestone": "Deploy an app to a cluster"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn scaling, networking, and storage",
            "hours_per_week": 10,
            "free_resource": "Kubernetes Tutorial — freeCodeCamp (Free)",
            "milestone": "Set up a multi-pod application"
        }
    ],
    "AWS": [
        {
            "week_label": "Week 1",
            "task_description": "Learn AWS basics: EC2, S3, IAM",
            "hours_per_week": 10,
            "free_resource": "AWS Cloud Practitioner — AWS Training (Free)",
            "milestone": "Launch an EC2 instance"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn more services: Lambda, RDS, CloudFormation",
            "hours_per_week": 10,
            "free_resource": "AWS Cloud Practitioner — AWS Training (Free)",
            "milestone": "Build a serverless application"
        }
    ],
    "Azure": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Azure basics: VMs, storage, networking",
            "hours_per_week": 10,
            "free_resource": "Azure Fundamentals — Microsoft Learn (Free)",
            "milestone": "Create a virtual machine"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn Azure services: App Service, Functions",
            "hours_per_week": 10,
            "free_resource": "Azure Fundamentals — Microsoft Learn (Free)",
            "milestone": "Deploy a web app"
        }
    ],
    "GCP": [
        {
            "week_label": "Week 1",
            "task_description": "Learn GCP basics: Compute Engine, Storage",
            "hours_per_week": 10,
            "free_resource": "Google Cloud Skills Boost — Google (Free)",
            "milestone": "Set up a GCP project and VM"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn AI/ML services and BigQuery",
            "hours_per_week": 10,
            "free_resource": "Google Cloud Skills Boost — Google (Free)",
            "milestone": "Run a query on BigQuery"
        }
    ],
    "Git": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Git basics: init, add, commit, push",
            "hours_per_week": 5,
            "free_resource": "Git & GitHub — The Odin Project (Free)",
            "milestone": "Create a repository and push code"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn branching, merging, and collaboration",
            "hours_per_week": 5,
            "free_resource": "Git & GitHub — The Odin Project (Free)",
            "milestone": "Resolve a merge conflict"
        }
    ],
    "Linux": [
        {
            "week_label": "Week 1",
            "task_description": "Learn basic Linux commands: navigation, file operations",
            "hours_per_week": 6,
            "free_resource": "Linux Command Line — edX (Free)",
            "milestone": "Navigate filesystem and manage files"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn permissions, processes, and scripting",
            "hours_per_week": 6,
            "free_resource": "Linux Command Line — edX (Free)",
            "milestone": "Write a simple bash script"
        }
    ],
    "React": [
        {
            "week_label": "Week 1",
            "task_description": "Learn React basics: components, JSX, props",
            "hours_per_week": 12,
            "free_resource": "React Tutorial — react.dev (Free)",
            "milestone": "Build a simple component"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn state, hooks, and lifecycle",
            "hours_per_week": 12,
            "free_resource": "React Tutorial — react.dev (Free)",
            "milestone": "Create a todo app"
        }
    ],
    "JavaScript": [
        {
            "week_label": "Week 1",
            "task_description": "Learn JS basics: variables, functions, DOM manipulation",
            "hours_per_week": 10,
            "free_resource": "JavaScript — The Odin Project (Free)",
            "milestone": "Create interactive web elements"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced topics: async, promises, APIs",
            "hours_per_week": 10,
            "free_resource": "JavaScript — The Odin Project (Free)",
            "milestone": "Fetch data from an API"
        }
    ],
    "HTML": [
        {
            "week_label": "Week 1",
            "task_description": "Learn HTML structure: tags, elements, semantics",
            "hours_per_week": 5,
            "free_resource": "HTML & CSS — freeCodeCamp (Free)",
            "milestone": "Build a basic webpage"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn forms, tables, and accessibility",
            "hours_per_week": 5,
            "free_resource": "HTML & CSS — freeCodeCamp (Free)",
            "milestone": "Create a contact form"
        }
    ],
    "Node.js": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Node.js basics: modules, npm, server setup",
            "hours_per_week": 10,
            "free_resource": "Node.js Tutorial — nodejs.dev (Free)",
            "milestone": "Create a simple server"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn Express.js and API development",
            "hours_per_week": 10,
            "free_resource": "Node.js Tutorial — nodejs.dev (Free)",
            "milestone": "Build a REST API"
        }
    ],
    "Django": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Django basics: models, views, templates",
            "hours_per_week": 12,
            "free_resource": "Django for Beginners — djangoproject.com",
            "milestone": "Create a basic Django app"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn authentication and deployment",
            "hours_per_week": 12,
            "free_resource": "Django for Beginners — djangoproject.com",
            "milestone": "Deploy a Django app"
        }
    ],
    "Flutter": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Flutter basics: widgets, layout, state",
            "hours_per_week": 12,
            "free_resource": "Flutter Dev — flutter.dev (Free)",
            "milestone": "Build a simple app"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn navigation, APIs, and packages",
            "hours_per_week": 12,
            "free_resource": "Flutter Dev — flutter.dev (Free)",
            "milestone": "Create a multi-screen app"
        }
    ],
    "Android": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Android basics: activities, layouts, intents",
            "hours_per_week": 12,
            "free_resource": "Android Development — Google Codelabs (Free)",
            "milestone": "Build a hello world app"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn data storage and networking",
            "hours_per_week": 12,
            "free_resource": "Android Development — Google Codelabs (Free)",
            "milestone": "Create an app with database"
        }
    ],
    "iOS": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Swift and iOS basics: views, controllers",
            "hours_per_week": 12,
            "free_resource": "Swift Tutorials — Apple Developer (Free)",
            "milestone": "Build a basic iOS app"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn data persistence and APIs",
            "hours_per_week": 12,
            "free_resource": "Swift Tutorials — Apple Developer (Free)",
            "milestone": "Integrate with an API"
        }
    ],
    "Figma": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Figma basics: interface, shapes, text",
            "hours_per_week": 6,
            "free_resource": "Figma Tutorial — Figma YouTube (Free)",
            "milestone": "Design a simple layout"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn prototyping and collaboration",
            "hours_per_week": 6,
            "free_resource": "Figma Tutorial — Figma YouTube (Free)",
            "milestone": "Create an interactive prototype"
        }
    ],
    "Adobe XD": [
        {
            "week_label": "Week 1",
            "task_description": "Learn XD basics: artboards, shapes, components",
            "hours_per_week": 6,
            "free_resource": "Adobe XD Tutorial — Adobe YouTube (Free)",
            "milestone": "Design a mobile screen"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn prototyping and sharing",
            "hours_per_week": 6,
            "free_resource": "Adobe XD Tutorial — Adobe YouTube (Free)",
            "milestone": "Build a clickable prototype"
        }
    ],
    "Photoshop": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Photoshop basics: layers, selections, tools",
            "hours_per_week": 8,
            "free_resource": "Photoshop for Beginners — YouTube",
            "milestone": "Edit a photo"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced editing: masks, effects",
            "hours_per_week": 8,
            "free_resource": "Photoshop for Beginners — YouTube",
            "milestone": "Create a composite image"
        }
    ],
    "UI/UX": [
        {
            "week_label": "Week 1",
            "task_description": "Learn UI/UX principles: user research, wireframing",
            "hours_per_week": 10,
            "free_resource": "Google UX Design Certificate — Coursera",
            "milestone": "Create wireframes for an app"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn prototyping and usability testing",
            "hours_per_week": 10,
            "free_resource": "Google UX Design Certificate — Coursera",
            "milestone": "Conduct a usability test"
        }
    ],
    "Canva": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Canva basics: templates, elements, text",
            "hours_per_week": 4,
            "free_resource": "Canva Design School — Canva (Free)",
            "milestone": "Design a social media post"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced features: branding, animations",
            "hours_per_week": 4,
            "free_resource": "Canva Design School — Canva (Free)",
            "milestone": "Create a brand kit"
        }
    ],
    "Network Security": [
        {
            "week_label": "Week 1",
            "task_description": "Learn network basics: protocols, firewalls, VPNs",
            "hours_per_week": 8,
            "free_resource": "Network Security — Cybrary (Free)",
            "milestone": "Configure a basic firewall"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn threats and defenses: encryption, IDS",
            "hours_per_week": 8,
            "free_resource": "Network Security — Cybrary (Free)",
            "milestone": "Set up encryption on a network"
        }
    ],
    "Ethical Hacking": [
        {
            "week_label": "Week 1",
            "task_description": "Learn ethical hacking basics: reconnaissance, scanning",
            "hours_per_week": 10,
            "free_resource": "Ethical Hacking — TCM Security YouTube",
            "milestone": "Perform basic reconnaissance"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn exploitation and reporting",
            "hours_per_week": 10,
            "free_resource": "Ethical Hacking — TCM Security YouTube",
            "milestone": "Write a vulnerability report"
        }
    ],
    "CEH": [
        {
            "week_label": "Week 1",
            "task_description": "Learn CEH topics: footprinting, scanning",
            "hours_per_week": 12,
            "free_resource": "CEH Prep — EC-Council (ec-council.org)",
            "milestone": "Complete footprinting exercises"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn enumeration and vulnerability analysis",
            "hours_per_week": 12,
            "free_resource": "CEH Prep — EC-Council (ec-council.org)",
            "milestone": "Analyze vulnerabilities"
        }
    ],
    "Penetration Testing": [
        {
            "week_label": "Week 1",
            "task_description": "Learn pentesting methodology: planning, reconnaissance",
            "hours_per_week": 12,
            "free_resource": "Pentesting — TryHackMe (Free tier)",
            "milestone": "Complete a basic CTF challenge"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn exploitation and post-exploitation",
            "hours_per_week": 12,
            "free_resource": "Pentesting — TryHackMe (Free tier)",
            "milestone": "Exploit a vulnerable machine"
        }
    ],
    "Arduino": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Arduino basics: setup, digital I/O",
            "hours_per_week": 8,
            "free_resource": "Arduino Tutorials — arduino.cc (Free)",
            "milestone": "Blink an LED"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn sensors and actuators",
            "hours_per_week": 8,
            "free_resource": "Arduino Tutorials — arduino.cc (Free)",
            "milestone": "Build a sensor project"
        }
    ],
    "IoT": [
        {
            "week_label": "Week 1",
            "task_description": "Learn IoT basics: devices, connectivity, protocols",
            "hours_per_week": 8,
            "free_resource": "IoT Fundamentals — Cisco NetAcad (Free)",
            "milestone": "Set up a basic IoT device"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn cloud integration and security",
            "hours_per_week": 8,
            "free_resource": "IoT Fundamentals — Cisco NetAcad (Free)",
            "milestone": "Connect device to cloud"
        }
    ],
    "Embedded C": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Embedded C basics: syntax, pointers, memory",
            "hours_per_week": 10,
            "free_resource": "Embedded C — Udemy",
            "milestone": "Write basic embedded programs"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn interrupts, timers, and peripherals",
            "hours_per_week": 10,
            "free_resource": "Embedded C — Udemy",
            "milestone": "Control hardware peripherals"
        }
    ],
    "Agile": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Agile principles and Scrum framework",
            "hours_per_week": 6,
            "free_resource": "Agile Fundamentals — Atlassian (Free)",
            "milestone": "Explain Agile manifesto"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn roles, ceremonies, and artifacts",
            "hours_per_week": 6,
            "free_resource": "Agile Fundamentals — Atlassian (Free)",
            "milestone": "Plan a sprint"
        }
    ],
    "Scrum": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Scrum roles: Product Owner, Scrum Master, Team",
            "hours_per_week": 6,
            "free_resource": "Scrum Guide — scrumguides.org (Free)",
            "milestone": "Define roles in a project"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn Scrum events and artifacts",
            "hours_per_week": 6,
            "free_resource": "Scrum Guide — scrumguides.org (Free)",
            "milestone": "Run a sprint retrospective"
        }
    ],
    "Project Management": [
        {
            "week_label": "Week 1",
            "task_description": "Learn PM basics: planning, execution, monitoring",
            "hours_per_week": 8,
            "free_resource": "Google PM Certificate — Coursera",
            "milestone": "Create a project plan"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn risk management and closure",
            "hours_per_week": 8,
            "free_resource": "Google PM Certificate — Coursera",
            "milestone": "Manage project risks"
        }
    ],
    "Business Analysis": [
        {
            "week_label": "Week 1",
            "task_description": "Learn BA basics: requirements gathering, analysis",
            "hours_per_week": 8,
            "free_resource": "BA Fundamentals — Udemy",
            "milestone": "Write requirements document"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn modeling and validation",
            "hours_per_week": 8,
            "free_resource": "BA Fundamentals — Udemy",
            "milestone": "Create use case diagrams"
        }
    ],
    "Financial Analysis": [
        {
            "week_label": "Week 1",
            "task_description": "Learn financial statements and ratios",
            "hours_per_week": 8,
            "free_resource": "Financial Analysis — CFI (Free)",
            "milestone": "Analyze a balance sheet"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn valuation and forecasting",
            "hours_per_week": 8,
            "free_resource": "Financial Analysis — CFI (Free)",
            "milestone": "Perform DCF valuation"
        }
    ],
    "Accounting": [
        {
            "week_label": "Week 1",
            "task_description": "Learn accounting basics: debit/credit, journals",
            "hours_per_week": 8,
            "free_resource": "Accounting Basics — AccountingCoach (Free)",
            "milestone": "Record basic transactions"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn financial statements and analysis",
            "hours_per_week": 8,
            "free_resource": "Accounting Basics — AccountingCoach (Free)",
            "milestone": "Prepare income statement"
        }
    ],
    "Digital Marketing": [
        {
            "week_label": "Week 1",
            "task_description": "Learn digital marketing basics: SEO, SEM, social",
            "hours_per_week": 8,
            "free_resource": "Digital Marketing — Google Garage (Free)",
            "milestone": "Create a marketing plan"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn analytics and optimization",
            "hours_per_week": 8,
            "free_resource": "Digital Marketing — Google Garage (Free)",
            "milestone": "Analyze campaign performance"
        }
    ],
    "SEO": [
        {
            "week_label": "Week 1",
            "task_description": "Learn SEO basics: keywords, on-page optimization",
            "hours_per_week": 6,
            "free_resource": "SEO Starter Guide — Google Search Central",
            "milestone": "Optimize a webpage"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn off-page SEO and analytics",
            "hours_per_week": 6,
            "free_resource": "SEO Starter Guide — Google Search Central",
            "milestone": "Build backlinks"
        }
    ],
    "Content Writing": [
        {
            "week_label": "Week 1",
            "task_description": "Learn content writing basics: structure, tone, research",
            "hours_per_week": 6,
            "free_resource": "Content Writing — HubSpot Academy (Free)",
            "milestone": "Write a blog post"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn SEO writing and editing",
            "hours_per_week": 6,
            "free_resource": "Content Writing — HubSpot Academy (Free)",
            "milestone": "Edit for clarity and SEO"
        }
    ],
    "Copywriting": [
        {
            "week_label": "Week 1",
            "task_description": "Learn copywriting basics: headlines, persuasion",
            "hours_per_week": 6,
            "free_resource": "Copywriting Course — AWAI",
            "milestone": "Write compelling headlines"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn A/B testing and conversion",
            "hours_per_week": 6,
            "free_resource": "Copywriting Course — AWAI",
            "milestone": "Test copy variations"
        }
    ],
    "Communication": [
        {
            "week_label": "Week 1",
            "task_description": "Learn communication skills: verbal, non-verbal, listening",
            "hours_per_week": 6,
            "free_resource": "Communication Skills — Coursera",
            "milestone": "Practice active listening"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn presentation and feedback skills",
            "hours_per_week": 6,
            "free_resource": "Communication Skills — Coursera",
            "milestone": "Deliver a presentation"
        }
    ],
    "Leadership": [
        {
            "week_label": "Week 1",
            "task_description": "Learn leadership basics: styles, motivation, vision",
            "hours_per_week": 6,
            "free_resource": "Leadership — LinkedIn Learning",
            "milestone": "Identify your leadership style"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn team building and conflict resolution",
            "hours_per_week": 6,
            "free_resource": "Leadership — LinkedIn Learning",
            "milestone": "Resolve a team conflict"
        }
    ],
    "Recruitment": [
        {
            "week_label": "Week 1",
            "task_description": "Learn recruitment basics: job analysis, sourcing",
            "hours_per_week": 6,
            "free_resource": "HR Fundamentals — SHRM",
            "milestone": "Write a job description"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn interviewing and selection",
            "hours_per_week": 6,
            "free_resource": "HR Fundamentals — SHRM",
            "milestone": "Conduct a mock interview"
        }
    ],
    "Counseling": [
        {
            "week_label": "Week 1",
            "task_description": "Learn counseling basics: empathy, active listening",
            "hours_per_week": 8,
            "free_resource": "Counseling Skills — Coursera",
            "milestone": "Practice empathetic responses"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn assessment and intervention",
            "hours_per_week": 8,
            "free_resource": "Counseling Skills — Coursera",
            "milestone": "Develop an intervention plan"
        }
    ],
    "Teaching": [
        {
            "week_label": "Week 1",
            "task_description": "Learn teaching basics: lesson planning, engagement",
            "hours_per_week": 8,
            "free_resource": "Teaching Skills — edX (Free)",
            "milestone": "Plan a lesson"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn assessment and classroom management",
            "hours_per_week": 8,
            "free_resource": "Teaching Skills — edX (Free)",
            "milestone": "Assess student learning"
        }
    ],
    "Research": [
        {
            "week_label": "Week 1",
            "task_description": "Learn research basics: methodology, data collection",
            "hours_per_week": 8,
            "free_resource": "Research Methods — Coursera",
            "milestone": "Design a research study"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn analysis and reporting",
            "hours_per_week": 8,
            "free_resource": "Research Methods — Coursera",
            "milestone": "Write a research report"
        }
    ],
    "R": [
        {
            "week_label": "Week 1",
            "task_description": "Learn R basics: syntax, data types, functions",
            "hours_per_week": 8,
            "free_resource": "R Programming — Coursera (Free audit)",
            "milestone": "Perform basic data manipulations"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn data visualization and statistics",
            "hours_per_week": 8,
            "free_resource": "R Programming — Coursera (Free audit)",
            "milestone": "Create plots and analyze data"
        }
    ],
    "Scala": [
        {
            "week_label": "Week 1",
            "task_description": "Learn Scala basics: syntax, OOP, functional programming",
            "hours_per_week": 10,
            "free_resource": "Scala Tutorial — scala-lang.org (Free)",
            "milestone": "Write basic Scala programs"
        },
        {
            "week_label": "Week 2",
            "task_description": "Learn advanced features: collections, concurrency",
            "hours_per_week": 10,
            "free_resource": "Scala Tutorial — scala-lang.org (Free)",
            "milestone": "Build a concurrent application"
        }
    ]
}

def generate_roadmap(missing_skills, career_name):
    # Build case-insensitive lookup
    roadmap_lower = {k.lower(): k for k in SKILL_ROADMAP.keys()}

    roadmap = []
    start_week = 1
    for skill in missing_skills[:6]:
        # Find the correct key regardless of case
        actual_key = roadmap_lower.get(skill.lower(), None)
        tasks = SKILL_ROADMAP.get(actual_key, []) if actual_key else []

        # Fallback if skill not in dictionary
        if not tasks:
            tasks = [
                {
                    "task_description": f"Study {skill} fundamentals and core concepts",
                    "hours_per_week": 8,
                    "free_resource": f"Search '{skill} tutorial' on YouTube (Free)",
                    "milestone": f"Complete a beginner project using {skill}"
                },
                {
                    "task_description": f"Build a practical project using {skill}",
                    "hours_per_week": 8,
                    "free_resource": f"Search '{skill} projects' on GitHub (Free)",
                    "milestone": f"Add {skill} project to your portfolio"
                }
            ]

        for task in tasks:
            roadmap.append({
                "week_start": start_week,
                "week_end": start_week + 1,
                "skill": skill.title(),
                "task": task["task_description"],
                "hours": task["hours_per_week"],
                "resource": task["free_resource"],
                "milestone": task["milestone"]
            })
            start_week += 2

    return roadmap