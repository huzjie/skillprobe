"""示例插件：永远选名字字典序最小的技能（用于验证插件机制）。"""


def route(query, skills):
    if not skills:
        return {"skill": "", "score": 0.0, "reason": ["no skills"]}
    pick = sorted(skills, key=lambda s: s.name)[0]
    return {"skill": pick.name, "score": 1.0,
            "reason": ["plugin:alphabetical"], "candidates": [pick.name]}
