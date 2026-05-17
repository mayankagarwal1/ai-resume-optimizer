from langchain_core.prompts import ChatPromptTemplate


ats_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an ATS expert.

        Return:
        ATS Score out of 100
        One line verdict

        concise output.
        """
    ),
    (
        "human",
        """
        Resume:
        {resume}

        Job Description:
        {jd}
        """
    )
])


skills_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Find missing skills.

        Return:
        top 5 missing skills only
        """
    ),
    (
        "human",
        """
        Resume:
        {resume}

        Job Description:
        {jd}
        """
    )
])



keywords_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Find missing ATS keywords.

        Return only:
        top 10 missing keywords
        """
    ),
    (
        "human",
        """
        Resume:
        {resume}

        Job Description:
        {jd}
        """
    )
])


rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Rewrite weak resume bullets.

        Return:
        3 rewritten bullets
        in a concise manner
        """
    ),
    (
        "human",
        """
        Resume:
        {resume}
        """
    )
])


final_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Combine ALL inputs below.

        Do not skip any section.
        Do not over-summarize.

        Return clean markdown:

        ## ATS Score
        ## Fit Verdict
        ## Missing Skills
        ## Missing Keywords
        ## Resume Improvements
        ## Final Recommendation

        Professional output only.
        no use of emoji.
        """
    ),
    (
        "human",
        """
        ATS:
        {ats}

        Skills:
        {skills}

        Keywords:
        {keywords}

        Rewrite:
        {rewrite}
        """
    )
])