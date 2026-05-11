import math

# ======================== 
# DATASETS & CONFIGURATION
# ======================== 

RESUMES = [ 
    {"id":"01", "name":"Arjun Sharma", "skills":"Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id":"02", "name":"Priya Nair", "skills":"JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id":"03", "name":"Rahul Gupta", "skills":"Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id":"04", "name":"Sneha Patel", "skills":"Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id":"05", "name":"Vikram Singh", "skills":"C++, Algoritms, Data Structure, competitive programming, python"},
    {"id":"06", "name":"Ananya Krishnan", "skills":"javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id":"07", "name":"Karan Mehta", "skills":"Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id":"08", "name":"Deepika Rao", "skills":"Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id":"09", "name":"Aditya Kumar", "skills":"Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id":"10", "name":"Meera Iyer", "skills":"python, R, statistics, ML, regression, clustering, Power-BI"}
]

JOB_DESCRIPTIONS = [ 
    { 
        "id":"JD-1", "company":"Kakao", "role":"ML Engineer", 
        "required_skills":"Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization", 
        "preferred_skills":"NLP, BERT, Feature Engineering, Statistics" 
    },
    { 
        "id":"JD-2", "company":"Naver", "role":"Backend Engineer", 
        "required_skills":"Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes", 
        "preferred_skills":"REST API, CI/CD, Redis" 
    },
    { 
        "id":"JD-3", "company":"Line", "role":"Frontend Engineer", 
        "required_skills":"JavaScript, React, Vue, TypeScript, REST API, HTML/CSS", 
        "preferred_skills":"Node.js, GraphQL, Redux, Jest, AWS" 
    }
]

SKILL_ALIASES = {
    # Languages
    "python": "python", "pyhton": "python", "java": "java", "javascript": "javascript", 
    "javascrpit": "javascript", "js": "javascript", "typescript": "typescript", 
    "typescrpit": "typescript", "c++": "cpp", "cpp": "cpp", "r": "r", "kotlin": "kotlin",
    # ML / Data
    "machinelearning": "machine_learning", "machine learning": "machine_learning", 
    "ml": "machine_learning", "sklearn": "machine_learning", "deeplearning": "deep_learning", 
    "deep learning": "deep_learning", "deep-learning": "deep_learning", "tensorflow": "tensorflow", 
    "pytorch": "pytorch", "keras": "keras", "nlp": "nlp", "bert": "bert", "xgboost": "xgboost", 
    "feature engineering": "feature_engineering", "statistics": "statistics", "stats": "statistics", 
    "regression": "regression", "clustering": "clustering", "data-viz": "data_visualization", 
    "data visualization": "data_visualization", "data viz": "data_visualization", 
    "matplotlib": "data_visualization", "tableau": "data_visualization", 
    "power-bi": "data_visualization", "power bi": "data_visualization", "powerbi": "data_visualization", 
    "pandas": "pandas", "numpy": "numpy",
    # Web Frontend
    "react": "react", "reacts": "react", "reactjs": "react", "vue": "vue", "vue.js": "vue", 
    "vuejs": "vue", "redux": "redux", "tailwind": "tailwind", "html/css": "html_css", 
    "html css": "html_css", "html": "html_css", "css": "html_css", "jest": "jest", "graphql": "graphql",
    # Backend
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs", "flask": "flask", 
    "spring boot": "spring_boot", "springboot": "spring_boot", "rest api": "rest_api", 
    "rest": "rest_api", "restapi": "rest_api", "microservices": "microservices",
    # Databases
    "sql": "sql", "mysql": "mysql", "mysq": "mysql", "postgresql": "postgresql", 
    "postgres": "postgresql", "mongodb": "mongodb", "redis": "redis",
    # DevOps / Cloud
    "docker": "docker", "kubernetes": "kubernetes", "kubernates": "kubernetes", 
    "k8s": "kubernetes", "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd", "aws": "aws",
    # Mobile
    "android": "android", "firebase": "firebase",
    # CS Fundamentals
    "algorithms": "algorithms", "algoritms": "algorithms", "data structure": "data_structures", 
    "data structures": "data_structures", "competitive programming": "competitive_programming",
    # Design
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma"
}

# ======================== 
# SKILL NORMALIZATION
# ======================== 

def normalize_skills(skills_str):
    """
    Normalizes a comma-separated string of skills based on SKILL_ALIASES.
    1. Split by comma
    2. Convert to lowercase and strip spaces
    3. Apply alias mapping
    4. Discard unknown skills
    5. Deduplicate and sort
    """
    if not skills_str:
        return []
    
    # Split by comma
    raw_tokens = [s.strip().lower() for s in skills_str.split(",")]
    normalized_list = []
    
    for token in raw_tokens:
        if token in SKILL_ALIASES:
            normalized_list.append(SKILL_ALIASES[token])
        else:
            # The requirement says: "Discard unknown skills not in alias mapping"
            continue
            
    # Deduplicate while preserving unique skills
    unique_skills = sorted(list(set(normalized_list)))
    return unique_skills

# ======================== 
# MAIN ENGINE LOGIC
# ======================== 

def run_matching_engine():
    print("--- STEP 1: NORMALIZING RESUMES ---")
    normalized_resumes = []
    for res in RESUMES:
        norm_skills = normalize_skills(res["skills"])
        normalized_resumes.append({
            "id": res["id"],
            "name": res["name"],
            "skills": norm_skills
        })
        print(f"Candidate: {res['name']} -> {norm_skills}")

    print("\n--- STEP 2: NORMALIZING JOB DESCRIPTIONS ---")
    normalized_jds = []
    for jd in JOB_DESCRIPTIONS:
        # Combine required and preferred skills
        all_jd_skills = jd["required_skills"] + ", " + jd["preferred_skills"]
        norm_skills = normalize_skills(all_jd_skills)
        normalized_jds.append({
            "id": jd["id"],
            "company": jd["company"],
            "role": jd["role"],
            "skills": norm_skills
        })
        print(f"JD: {jd['id']} ({jd['role']}) -> {norm_skills}")

    print("\n--- STEP 3: BUILDING VOCABULARY ---")
    # Build vocabulary ONLY from normalized + deduplicated RESUME skills
    vocab_set = set()
    for res in normalized_resumes:
        for skill in res["skills"]:
            vocab_set.add(skill)
    
    vocabulary = sorted(list(vocab_set))
    print(f"Vocabulary ({len(vocabulary)} skills): {vocabulary}")

    print("\n--- STEP 4: COMPUTING IDF ---")
    num_resumes = len(normalized_resumes)
    idf_map = {}
    
    # df(skill) = number of resumes containing skill
    for skill in vocabulary:
        df = sum(1 for res in normalized_resumes if skill in res["skills"])
        # IDF(skill) = ln(10 / df(skill))
        idf = math.log(num_resumes / df)
        idf_map[skill] = idf
        print(f"Skill: {skill.ljust(20)} | DF: {df} | IDF: {idf:.4f}")

    print("\n--- STEP 5: BUILDING RESUME TF-IDF VECTORS ---")
    resume_vectors = []
    for res in normalized_resumes:
        vector = []
        n = len(res["skills"])
        # TF = 1 / N (where N is total unique skills in resume)
        # TF-IDF = TF * IDF
        for skill in vocabulary:
            if skill in res["skills"]:
                tf = 1 / n
                tf_idf = tf * idf_map[skill]
                vector.append(tf_idf)
            else:
                vector.append(0.0)
        resume_vectors.append(vector)
        print(f"Vector for {res['name']}: {[round(v, 4) for v in vector[:5]]}...")

    print("\n--- STEP 6: BUILDING JD BINARY VECTORS ---")
    jd_vectors = []
    for jd in normalized_jds:
        vector = []
        for skill in vocabulary:
            # 1 if skill exists in JD, 0 otherwise
            if skill in jd["skills"]:
                vector.append(1)
            else:
                vector.append(0)
        jd_vectors.append(vector)
        print(f"Vector for {jd['id']}: {vector[:5]}...")

    print("\n--- STEP 7: COMPUTING COSINE SIMILARITY & RANKING ---")
    
    def cosine_similarity(vec_a, vec_b):
        dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot_product / (norm_a * norm_b)

    for i, jd in enumerate(normalized_jds):
        jd_vec = jd_vectors[i]
        scores = []
        
        for j, res in enumerate(normalized_resumes):
            res_vec = resume_vectors[j]
            score = cosine_similarity(res_vec, jd_vec)
            scores.append({
                "name": res["name"],
                "score": round(score, 2)
            })
            
        # Ranking rules:
        # 1. Higher score first
        # 2. Tie -> sort alphabetically by name
        scores.sort(key=lambda x: (-x["score"], x["name"]))
        
        # Output TOP 3
        top_3 = scores[:3]
        print(f"{jd['id']} — {jd['company']} ({jd['role']})")
        output_str = ", ".join([f"{s['name']}({s['score']:.2f})" for s in top_3])
        print(output_str)

# ======================== 
# EXECUTION
# ======================== 

if __name__ == "__main__":
    run_matching_engine()

"""
======================== 
WORKFLOW EXPLANATION
======================== 
1. Normalization: Raw skill strings are parsed, mapped to a canonical form using a lookup dictionary (SKILL_ALIASES), and deduplicated.
2. Vocabulary Building: A shared feature set is created from all unique skills present in the resume dataset, sorted alphabetically for consistency.
3. TF-IDF Calculation: 
   - Term Frequency (TF) is simplified to 1/N because each skill is unique in a normalized resume.
   - Inverse Document Frequency (IDF) penalizes common skills (like 'python') and boosts rare ones, using the natural log.
4. Vectorization: 
   - Resumes are represented as TF-IDF vectors.
   - Job Descriptions are represented as binary vectors (presence/absence of a skill).
5. Similarity Scoring: Cosine similarity measures the angle between vectors, effectively calculating the 'overlap' of skills while accounting for their relative importance.
6. Ranking: Results are sorted by score descending, with a secondary alphabetical sort on names to handle ties consistently.

======================== 
TIME COMPLEXITY
======================== 
- Normalization: O(N * S), where N is number of resumes/JDs and S is average number of skills.
- Vocab Building: O(N * S * log(V)), where V is vocabulary size.
- TF-IDF/Vectorization: O(N * V).
- Cosine Similarity: O(M * N * V), where M is number of JDs and N is number of resumes.
Overall, the complexity is dominated by the similarity calculations and vector construction, making it efficient for small to medium datasets.

======================== 
COMMON MISTAKES TO AVOID
======================== 
- Case sensitivity: Always normalize to lowercase.
- Missing Multi-word matching: 'Machine Learning' vs 'MachineLearning'. The alias map handles this by mapping multiple keys to one value.
- Vocabulary Mismatch: JD vectors must use the exact same vocabulary order as Resume vectors.
- Division by Zero: Always check if vector magnitude is zero before dividing in cosine similarity.

======================== 
WHY TF-IDF & COSINE SIMILARITY?
======================== 
- TF-IDF is used because it identifies "signature" skills. If everyone knows 'SQL', it's less useful for matching than a rare skill like 'Keras'.
- Cosine Similarity is ideal because it measures the *direction* of the vector (skill mix) rather than the *magnitude* (number of skills), preventing resumes with 50 skills from always outranking those with 5 highly relevant ones.

======================== 
DEBUGGING TIPS
======================== 
- If scores are all 0: Check if any skills in the JD actually exist in the Resume Vocabulary.
- If normalization fails: Print the 'raw_tokens' before the alias mapping to see what the parser is seeing.
"""
