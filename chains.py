from prompts import ats_prompt, skills_prompt, keywords_prompt, rewrite_prompt, final_prompt
from utils import get_llm
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

llm = get_llm()
parser = StrOutputParser()


ats_chain = ats_prompt | llm | parser
skills_chain = skills_prompt | llm | parser
keywords_chain = keywords_prompt | llm | parser
rewrite_chain = rewrite_prompt | llm | parser

parallel_chain = RunnableParallel(
    ats = ats_chain,
    skills = skills_chain,
    keywords= keywords_chain,
    rewrite = rewrite_chain,
    
)

final_chain = parallel_chain | final_prompt | llm | parser
