import csv

csv_data = [
    ["certificate_name", "provider", "description", "course_url", "exam_url"],
    [
        "AI for Business Leaders", "Udacity",
        "Master the foundations of AI and machine learning to drive business strategy, lead technical projects, and make critical product decisions.",
        "https://www.udacity.com/course/ai-for-business-leaders--nd054", ""
    ],
    [
        "AIGP - AI Governance Professional", "IAPP",
        "Demonstrate your ability to implement and manage AI governance frameworks to ensure safety, ethics, and regulatory compliance.",
        "https://iapp.org/train/aigp-training", "https://iapp.org/certify/aigp"
    ],
    [
        "Generative AI for Everyone", "DeepLearning.AI",
        "Understand Generative AI's capabilities, limitations, and impact, and learn to apply generative tools in your daily business operations.",
        "https://www.coursera.org/learn/generative-ai-for-everyone", "https://www.deeplearning.ai/courses/generative-ai-for-everyone"
    ],
    [
        "LangChain for LLM Application Development", "DeepLearning.AI",
        "Learn to build powerful applications using Large Language Models (LLMs) with the open-source LangChain framework.",
        "https://www.coursera.org/projects/langchain-for-llm-application-development-project", "https://www.deeplearning.ai/courses/langchain"
    ],
    [
        "Generative AI: Prompt Engineering Basics", "Coursera - IBM",
        "Get introduced to the art and science of prompt engineering, including writing effective prompts for ChatGPT, Claude, and Gemini.",
        "https://www.coursera.org/learn/generative-ai-prompt-engineering-for-everyone", ""
    ],
    [
        "GenAIBIZ - Generative AI for Business", "CERTNEXUS",
        "Understand the business implications of Generative AI, security concerns, ethical considerations, and how to define AI-driven growth paths.",
        "", "https://certnexus.com/genaibiz/"
    ],
    [
        "Generative AI: Introduction and Applications", "Coursera - IBM",
        "Explore how generative AI is transforming industries, analyze real-world applications, and develop practical hands-on experience.",
        "https://www.coursera.org/learn/generative-ai-introduction-and-applications", ""
    ],
    [
        "Salesforce Certified AI Associate", "Salesforce",
        "Validate your foundational knowledge of AI principles, ethics, data considerations, and Salesforce AI implementations.",
        "", "https://trailhead.salesforce.com/en/credentials/aiassociate"
    ],
    [
        "Microsoft Certified: Azure AI Fundamentals (AI-900)", "Microsoft",
        "Showcase your foundational knowledge of machine learning and artificial intelligence concepts and related Microsoft Azure services.",
        "https://learn.microsoft.com/en-us/training/courses/ai-900t00", "https://learn.microsoft.com/credentials/certifications/azure-ai-fundamentals/"
    ],
    [
        "Machine Learning Specialization", "Stanford / DeepLearning.AI",
        "A foundational program by Andrew Ng that covers linear regression, neural networks, decision trees, clustering, and recommender systems.",
        "https://www.coursera.org/specializations/machine-learning-introduction", ""
    ],
    [
        "Generative AI Leader", "Google Cloud",
        "A credentials program designed for business leaders to evaluate generative AI opportunities and drive strategic alignment on Cloud.",
        "https://cloud.google.com/learn/certification/generative-ai-leader", "https://www.skills.google/paths/1951"
    ],
    [
        "HCIA - AI (Beginner)", "Huawei",
        "Provides basic concepts of artificial intelligence, deep learning frameworks, and Huawei's full-stack AI solutions.",
        "https://edu.huaweicloud.com/intl/en-us/certificationindex/career/aie.html", ""
    ],
    [
        "Artificial Intelligence Foundation", "CCC",
        "Gain a comprehensive understanding of AI fundamentals, history, cognitive computing, and the ethical impact of automation.",
        "", "https://www.cloudcredential.org/product/artificial-intelligence-ai-foundation/"
    ],
    [
        "AWS Certified AI Practitioner", "AWS",
        "Designed to showcase an individual's overall understanding of AI and ML concepts, use cases, and AWS services.",
        "https://www.coursera.org/learn/aws-certified-ai-practitioner", "https://aws.amazon.com/certification/certified-ai-practitioner/"
    ],
    [
        "Deep Learning Specialization", "DeepLearning.AI",
        "Build and train deep neural networks, CNNs, RNNs, LSTMs, Transformers, and apply them to computer vision and NLP tasks.",
        "https://www.coursera.org/specializations/deep-learning", "https://www.deeplearning.ai/courses/deep-learning-specialization"
    ],
    [
        "AIE - Artificial Intelligence Engineer", "ARTIBA",
        "Verify your engineering capacity in AI algorithms, neural network design, NLP, and advanced cognitive robotics.",
        "", "https://www.artiba.org/certification/artificial-intelligence-engineer"
    ],
    [
        "CAIE - Certified AI Engineer", "USAII",
        "Accredits your expertise in supervised/unsupervised learning, natural language processing, and deep learning implementations.",
        "", "https://www.usaii.org/artificial-intelligence-certifications/certified-artificial-intelligence-engineer"
    ],
    [
        "CAIC - Certified AI Consultant", "USAII",
        "Validate your expert consultative skills in scaling AI products, workflow automation, and organizational change management.",
        "", "https://www.usaii.org/artificial-intelligence-certifications/certified-artificial-intelligence-consultant"
    ],
    [
        "Artificial Intelligence Engineer", "Simplilearn - IBM",
        "Co-developed with IBM, this course teaches deep learning, reinforcement learning, NLP, computer vision, and Keras/PyTorch.",
        "https://www.simplilearn.com/pgp-artificial-intelligence-certification-course", ""
    ],
    [
        "ChatGPT Prompt Engineering for Developers", "DeepLearning.AI",
        "Learn prompt engineering best practices for building powerful application workflows using Large Language Models.",
        "https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers", ""
    ],
    [
        "Generative AI with Large Language Models", "DeepLearning.AI",
        "Gain a deep understanding of generative AI workflows, instruction fine-tuning, RLHF, and advanced LLM deployment.",
        "https://www.coursera.org/learn/generative-ai-with-llms", "https://www.deeplearning.ai/courses/generative-ai-with-llms"
    ],
    [
        "GANs Specialization", "DeepLearning.AI",
        "Master Generative Adversarial Networks (GANs), image translation, and conditional generation with PyTorch.",
        "https://www.coursera.org/specializations/generative-adversarial-networks-gans", ""
    ],
    [
        "Prompt Engineering for ChatGPT", "Vanderbilt",
        "Learn advanced prompt patterns, template engineering, and custom application workflows using OpenAI's ChatGPT.",
        "https://www.coursera.org/learn/prompt-engineering-vanderbilt", ""
    ],
    [
        "Generative AI for Software Developers", "Coursera - IBM",
        "Understand how software engineers can leverage generative AI models to write, test, debug, and document application code.",
        "https://www.coursera.org/specializations/generative-ai-for-software-developers", ""
    ],
    [
        "IBM Certified Associate Developer - Quantum", "IBM",
        "Demonstrate foundational capability in creating and executing quantum computing programs using the Qiskit framework.",
        "", "https://www.ibm.com/training/certification/C0003102"
    ],
    [
        "AWS Certified ML Engineer - Associate", "AWS",
        "Demonstrate your ability to scale, deploy, monitor, and optimize machine learning models on the AWS cloud platform.",
        "", "https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/"
    ],
    [
        "Azure Data Scientist Associate (DP-100)", "Microsoft",
        "Design and implement a data science solution on Azure, train ML models, and manage machine learning workspaces.",
        "https://learn.microsoft.com/en-us/training/courses/dp-100t00", "https://learn.microsoft.com/credentials/certifications/azure-data-scientist/"
    ],
    [
        "AWS Certified Data Engineer - Associate", "AWS",
        "Validate skills in core data engineering tasks, pipeline scaling, AWS analytics services, and database optimizations.",
        "", "https://aws.amazon.com/certification/certified-data-engineer-associate/"
    ],
    [
        "Certified Ethical Emerging Technologist™", "CertNexus",
        "Validate knowledge of ethical AI design, data privacy laws, bias mitigation, and human-in-the-loop audit systems.",
        "", "https://certnexus.com/ceet/"
    ],
    [
        "NCA-GENM: Multimodal Generative AI", "NVIDIA",
        "Showcase proficiency in designing multimodal AI systems, image-to-text generation, and accelerated computing workloads.",
        "", "https://www.nvidia.com/en-us/training/certification/multimodal-generative-ai/"
    ],
    [
        "NCA-GENL: Generative AI and LLMs", "NVIDIA",
        "Certifies competency in tuning, deploying, and serving Large Language Models (LLMs) on NVIDIA's high-performance hardware.",
        "", "https://www.nvidia.com/en-us/training/certification/generative-ai-llms/"
    ],
    [
        "Azure AI Engineer Associate", "Microsoft",
        "Build, manage, and deploy AI solutions using Azure Cognitive Services, Cognitive Search, and Microsoft Bot Framework.",
        "https://learn.microsoft.com/en-us/training/courses/ai-102t00", "https://learn.microsoft.com/credentials/certifications/azure-ai-engineer-associate/"
    ],
    [
        "CAIP - Certified AI Practitioner", "CertNexus",
        "Validate vendor-neutral capabilities to implement practical machine learning algorithms and deep learning pipelines.",
        "", "https://certnexus.com/caip/"
    ],
    [
        "Databricks Certified Generative AI Engineer Associate", "Databricks",
        "Demonstrate capacity to design and scale production-grade Generative AI applications using Databricks Lakehouse.",
        "", "https://www.databricks.com/learn/certification/generative-ai-engineer-associate"
    ],
    [
        "AWS Certified Machine Learning Specialty", "AWS",
        "Demonstrate expertise in designing, implementing, deploying, and maintaining machine learning solutions on AWS cloud.",
        "", "https://aws.amazon.com/certification/certified-machine-learning-specialty/"
    ],
    [
        "Databricks Certified ML Associate", "Databricks",
        "Prove your understanding of machine learning algorithms, cross-validation, hyperparameter tuning, and MLflow workflows.",
        "", "https://www.databricks.com/learn/certification/machine-learning-associate"
    ],
    [
        "CAIS - Certified AI Scientist", "USAII",
        "Accredits top-tier leadership capability in advanced deep learning, quantum neural networks, and cognitive architecture design.",
        "", "https://www.usaii.org/artificial-intelligence-certifications/certified-artificial-intelligence-scientist"
    ],
    [
        "Generative AI for Data Scientists", "Coursera - IBM",
        "Learn to apply generative models, data synthesis, GANs, and fine-tune foundation models to optimize data analysis tasks.",
        "https://www.coursera.org/specializations/generative-ai-for-data-scientists", ""
    ],
    [
        "Machine Learning Engineering for Production (MLOps)", "DeepLearning.AI",
        "Master the design of production-ready ML pipelines, continuous deployment, model monitoring, and concept drift mitigation.",
        "https://www.coursera.org/specializations/machine-learning-engineering-for-production-mlops", "https://www.deeplearning.ai/courses/machine-learning-engineering-for-production-mlops"
    ],
    [
        "AI Engineering Professional", "Coursera - IBM",
        "A multi-course program covering Machine Learning, Deep Learning, Generative AI, NLP, and MLOps tools using IBM platforms.",
        "https://www.coursera.org/professional-certificates/ai-engineer", ""
    ],
    [
        "Google Cloud Professional ML Engineer", "Google Cloud",
        "Showcase your capacity to design, build, and productionize high-performing ML models on Google Cloud Platform.",
        "", "https://cloud.google.com/learn/certification/machine-learning-engineer"
    ],
    [
        "Generative AI Fundamentals Specialization", "Coursera - IBM",
        "Understand foundational LLMs, prompt patterns, fine-tuning, RAG frameworks, and deployment mechanics with IBM WatsonX.",
        "https://www.coursera.org/specializations/generative-ai-fundamentals", ""
    ],
    [
        "Professional Machine Learning Engineer", "Google",
        "Google's premier professional ML exam validating advanced architecture design, operationalization, and infrastructure pipelines.",
        "", "https://cloud.google.com/learn/certification/machine-learning-engineer"
    ],
    [
        "NCP-ADS: Accelerated Data Science", "NVIDIA",
        "Validate expertise in leveraging RAPIDS, CUDA, and NVIDIA GPUs to accelerate data loading, feature engineering, and model training.",
        "", "https://www.nvidia.com/en-us/training/certification/accelerated-data-science/"
    ],
    [
        "HCIA - AI (Advanced)", "Huawei",
        " Huawei's advanced credential for enterprise developers covering computer vision, neural translation models, and MindSpore pipelines.",
        "https://edu.huaweicloud.com/intl/en-us/certificationindex/career/aie.html", ""
    ],
    [
        "Databricks Certified ML Professional", "Databricks",
        "Prove your capability in building and scaling production machine learning models, distributed training, and advanced MLOps.",
        "", "https://www.databricks.com/learn/certification/machine-learning-professional"
    ]
]

with open("c:\\Users\\salam\\OneDrive\\سطح المكتب\\Git_Hub_Repos\\AI Professional Certificates\\certificate_links.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(csv_data)

print("Updated certificate_links.csv successfully!")
