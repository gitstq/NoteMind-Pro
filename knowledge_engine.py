"""
NoteMind-Pro - 知识引擎模块
基于纯Python实现TF-IDF文本相似度搜索、关键词提取、自动摘要生成和笔记关联推荐。
零外部依赖，仅使用Python标准库（math, collections, re）。
"""

import math
import re
import string
from collections import Counter, defaultdict
from storage import Storage
from config import Config


class KnowledgeEngine:
    """知识引擎 - TF-IDF搜索、关键词提取、摘要生成、关联推荐"""

    # 中文停用词
    STOP_WORDS_CN = set(
        "的 了 在 是 我 有 和 就 不 人 都 一 一个 上 也 很 到 说 要 去 你 会 着 没有 看 好 "
        "自己 这 他 她 它 们 那 些 么 什么 为 之 与 而 但 或 如果 因为 所以 虽然 可是 然而 "
        "已经 正在 将 要 可以 能够 应该 必须 可能 这个 那个 这些 那些 一个 没有 一些 一样 "
        "比较 更加 非常 特别 十分 相当 几乎 关于 通过 进行 使用 其中 根据 以及 对于 作为 "
        "以 为了 由于 因此 然后 接着 最后 同时 目前 当前 以来 之后 之前 以上 以下 之间 "
        "关于 通过 进行 使用 其中 根据 以及 对于 作为".split()
    )

    # 英文停用词
    STOP_WORDS_EN = set(
        "the a an is are was were be been being have has had do does did will would "
        "could should may might must shall can need to of in for on with at by from as "
        "into through during before after above below between out off over under again "
        "further then once here there when where why how all both each few more most "
        "other some such no nor not only own same so than too very just because but and "
        "or if while about up it its this that these those i me my we our you your he him "
        "his she her they them their what which who whom".split()
    )

    def __init__(self, storage=None):
        """
        初始化知识引擎
        :param storage: Storage实例
        """
        self.storage = storage or Storage()
        self.stop_words = self.STOP_WORDS_CN | self.STOP_WORDS_EN
        self.min_freq = Config.get("tfidf_min_freq", 1)

    # ==================== 文本预处理 ====================

    def tokenize(self, text):
        """
        分词：支持中文（按字/词切分）和英文（按空格切分）
        :param text: 输入文本
        :return: 词列表
        """
        if not text:
            return []

        text = text.lower()
        # 移除Markdown标记
        text = re.sub(r'[#*`~>\[\]()!|_\-]', ' ', text)
        # 移除数字和标点
        text = re.sub(r'[0-9' + re.escape(string.punctuation) + ']', ' ', text)

        # 英文分词
        en_tokens = re.findall(r'[a-z]{2,}', text)

        # 中文分词（简单按连续中文字符提取，每2-4个字为一组）
        cn_chars = re.findall(r'[\u4e00-\u9fff]+', text)
        cn_tokens = []
        for segment in cn_chars:
            # 生成2-gram和3-gram
            for n in (2, 3, 4):
                for i in range(len(segment) - n + 1):
                    cn_tokens.append(segment[i:i + n])
            # 也保留单字（用于短文本）
            if len(segment) <= 4:
                cn_tokens.append(segment)

        all_tokens = en_tokens + cn_tokens
        # 过滤停用词
        return [t for t in all_tokens if t not in self.stop_words and len(t) > 1]

    def tokenize_simple(self, text):
        """
        简单分词（用于搜索和展示）
        :param text: 输入文本
        :return: 词列表
        """
        text = text.lower()
        text = re.sub(r'[#*`~>\[\]()!|_\-]', ' ', text)
        # 中文按字切分，英文按空格切分
        tokens = re.findall(r'[\u4e00-\u9fff]|[a-z]+', text)
        return [t for t in tokens if t not in self.stop_words]

    # ==================== TF-IDF 实现 ====================

    def compute_tf(self, tokens):
        """
        计算词频(TF)
        :param tokens: 词列表
        :return: 词频字典
        """
        if not tokens:
            return {}
        counter = Counter(tokens)
        total = len(tokens)
        return {word: count / total for word, count in counter.items()}

    def compute_idf(self, documents):
        """
        计算逆文档频率(IDF)
        :param documents: 文档列表，每个文档是词列表
        :return: IDF字典
        """
        if not documents:
            return {}

        n = len(documents)
        # 统计每个词出现在多少个文档中
        doc_freq = defaultdict(int)
        for doc_tokens in documents:
            unique_tokens = set(doc_tokens)
            for token in unique_tokens:
                doc_freq[token] += 1

        # 计算IDF
        idf = {}
        for word, df in doc_freq.items():
            if df >= self.min_freq:
                idf[word] = math.log((n + 1) / (df + 1)) + 1  # 平滑IDF
        return idf

    def compute_tfidf(self, tokens, idf):
        """
        计算TF-IDF向量
        :param tokens: 词列表
        :param idf: IDF字典
        :return: TF-IDF字典
        """
        tf = self.compute_tf(tokens)
        tfidf = {}
        for word, tf_val in tf.items():
            if word in idf:
                tfidf[word] = tf_val * idf[word]
        return tfidf

    @staticmethod
    def cosine_similarity(vec1, vec2):
        """
        计算余弦相似度
        :param vec1: 向量1（字典）
        :param vec2: 向量2（字典）
        :return: 相似度值 [0, 1]
        """
        if not vec1 or not vec2:
            return 0.0

        # 获取共同词
        common_words = set(vec1.keys()) & set(vec2.keys())
        if not common_words:
            return 0.0

        # 点积
        dot_product = sum(vec1[w] * vec2[w] for w in common_words)

        # 向量长度
        norm1 = math.sqrt(sum(v ** 2 for v in vec1.values()))
        norm2 = math.sqrt(sum(v ** 2 for v in vec2.values()))

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)

    # ==================== 搜索功能 ====================

    def search(self, query, limit=None):
        """
        基于TF-IDF的语义搜索
        :param query: 搜索查询
        :param limit: 返回数量限制
        :return: 搜索结果列表，每个结果包含笔记信息和相似度分数
        """
        if limit is None:
            limit = Config.get("search_result_limit", 20)

        # 获取所有笔记
        notes = self.storage.query(
            "SELECT id, title, content FROM notes WHERE is_deleted = 0"
        )
        if not notes:
            return []

        # 对每个笔记分词
        documents = []
        note_tokens_map = {}
        for note in notes:
            tokens = self.tokenize(note["title"] + " " + note["content"])
            documents.append(tokens)
            note_tokens_map[note["id"]] = tokens

        # 计算IDF
        idf = self.compute_idf(documents)

        # 计算查询的TF-IDF
        query_tokens = self.tokenize(query)
        query_tfidf = self.compute_tfidf(query_tokens, idf)

        # 计算每篇笔记与查询的相似度
        results = []
        for note in notes:
            note_tfidf = self.compute_tfidf(note_tokens_map[note["id"]], idf)
            similarity = self.cosine_similarity(query_tfidf, note_tfidf)

            # 同时计算关键词匹配加分
            keyword_bonus = 0
            query_lower = query.lower()
            if query_lower in note["title"].lower():
                keyword_bonus += 0.3
            if query_lower in note["content"].lower():
                keyword_bonus += 0.1

            score = min(similarity + keyword_bonus, 1.0)
            if score > 0.05:  # 过滤低分结果
                results.append({
                    "note_id": note["id"],
                    "title": note["title"],
                    "content_preview": note["content"][:200] + "..." if len(note["content"]) > 200 else note["content"],
                    "score": round(score, 4),
                })

        # 按分数排序
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def find_similar_notes(self, note_id, limit=10):
        """
        查找与指定笔记相似的其他笔记
        :param note_id: 笔记ID
        :param limit: 返回数量
        :return: 相似笔记列表
        """
        # 获取目标笔记
        target_note = self.storage.query_one(
            "SELECT id, title, content FROM notes WHERE id = ? AND is_deleted = 0",
            (note_id,)
        )
        if not target_note:
            return []

        # 获取所有笔记
        notes = self.storage.query(
            "SELECT id, title, content FROM notes WHERE is_deleted = 0 AND id != ?",
            (note_id,)
        )
        if not notes:
            return []

        # 分词
        target_tokens = self.tokenize(target_note["title"] + " " + target_note["content"])
        documents = [target_tokens] + [self.tokenize(n["title"] + " " + n["content"]) for n in notes]
        idf = self.compute_idf(documents)
        target_tfidf = self.compute_tfidf(target_tokens, idf)

        results = []
        for note in notes:
            note_tokens = self.tokenize(note["title"] + " " + note["content"])
            note_tfidf = self.compute_tfidf(note_tokens, idf)
            similarity = self.cosine_similarity(target_tfidf, note_tfidf)
            if similarity > 0.05:
                results.append({
                    "note_id": note["id"],
                    "title": note["title"],
                    "score": round(similarity, 4),
                })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    # ==================== 关键词提取 ====================

    def extract_keywords(self, text, top_n=10):
        """
        从文本中提取关键词（基于TF-IDF）
        :param text: 输入文本
        :param top_n: 返回前N个关键词
        :return: 关键词列表，每个元素为 (keyword, score) 元组
        """
        if not text or not text.strip():
            return []

        # 获取所有笔记用于计算IDF
        all_notes = self.storage.query("SELECT content FROM notes WHERE is_deleted = 0")
        documents = [self.tokenize(n["content"]) for n in all_notes if n["content"]]
        documents.append(self.tokenize(text))
        idf = self.compute_idf(documents)

        # 计算当前文本的TF-IDF
        tokens = self.tokenize(text)
        tfidf = self.compute_tfidf(tokens, idf)

        # 排序取前N个
        sorted_keywords = sorted(tfidf.items(), key=lambda x: x[1], reverse=True)
        return sorted_keywords[:top_n]

    def extract_keywords_simple(self, text, top_n=10):
        """
        简单关键词提取（基于词频，无需全局IDF）
        :param text: 输入文本
        :param top_n: 返回前N个关键词
        :return: 关键词列表
        """
        if not text:
            return []
        tokens = self.tokenize(text)
        counter = Counter(tokens)
        # 过滤低频词
        filtered = {w: c for w, c in counter.items() if c >= 2}
        if not filtered:
            filtered = dict(counter.most_common(top_n * 2))
        sorted_words = sorted(filtered.items(), key=lambda x: x[1], reverse=True)
        return sorted_words[:top_n]

    # ==================== 自动摘要生成 ====================

    def generate_summary(self, text, max_length=None):
        """
        基于句子重要性的自动摘要生成
        :param text: 输入文本
        :param max_length: 摘要最大长度
        :return: 摘要文本
        """
        if not text or not text.strip():
            return ""

        if max_length is None:
            max_length = Config.get("summary_max_length", 200)

        # 如果文本已经很短，直接返回
        if len(text) <= max_length:
            return text.strip()

        # 分句
        sentences = self._split_sentences(text)
        if len(sentences) <= 2:
            return text[:max_length].strip()

        # 计算每个句子的重要性分数
        sentence_scores = []
        all_tokens = self.tokenize(text)
        word_freq = Counter(all_tokens)

        for i, sentence in enumerate(sentences):
            score = 0
            tokens = self.tokenize(sentence)
            if not tokens:
                sentence_scores.append(0)
                continue

            # 词频分数
            for token in tokens:
                score += word_freq.get(token, 0)

            # 位置分数（前面的句子更重要）
            position_score = 1.0 / (i + 1)
            score *= (1 + position_score)

            # 长度分数（适中的长度更好）
            length = len(sentence)
            if 20 < length < 200:
                score *= 1.2

            sentence_scores.append(score)

        # 按分数排序选择句子
        indexed_scores = list(enumerate(sentence_scores))
        indexed_scores.sort(key=lambda x: x[1], reverse=True)

        # 选择句子直到达到长度限制
        selected_indices = sorted([idx for idx, _ in indexed_scores])
        summary_parts = []
        current_length = 0

        for idx in selected_indices:
            sentence = sentences[idx]
            if current_length + len(sentence) <= max_length:
                summary_parts.append(sentence)
                current_length += len(sentence)
            if current_length >= max_length * 0.8:
                break

        if not summary_parts:
            return text[:max_length].strip()

        return "".join(summary_parts).strip()

    def _split_sentences(self, text):
        """
        分句（支持中文和英文）
        :param text: 输入文本
        :return: 句子列表
        """
        # 按中英文句号、感叹号、问号分句
        sentences = re.split(r'[。！？!?\n]+', text)
        # 过滤空句子和过短句子
        return [s.strip() for s in sentences if s.strip() and len(s.strip()) > 5]

    # ==================== 索引更新 ====================

    def update_search_index(self, note_id=None):
        """
        更新搜索索引
        :param note_id: 指定笔记ID，None表示更新全部
        """
        try:
            if note_id:
                notes = self.storage.query(
                    "SELECT id, title, content FROM notes WHERE id = ? AND is_deleted = 0",
                    (note_id,)
                )
            else:
                notes = self.storage.query(
                    "SELECT id, title, content FROM notes WHERE is_deleted = 0"
                )

            if not notes:
                return

            # 清除旧索引
            if note_id:
                self.storage.execute("DELETE FROM search_index WHERE note_id = ?", (note_id,))
            else:
                self.storage.execute("DELETE FROM search_index")

            # 获取所有笔记用于计算IDF
            all_notes = self.storage.query("SELECT id, title, content FROM notes WHERE is_deleted = 0")
            documents = [self.tokenize(n["title"] + " " + n["content"]) for n in all_notes]
            idf = self.compute_idf(documents)

            # 为每个笔记建立索引
            for note in notes:
                tokens = self.tokenize(note["title"] + " " + note["content"])
                tfidf = self.compute_tfidf(tokens, idf)
                for keyword, score in tfidf.items():
                    self.storage.execute(
                        "INSERT INTO search_index (note_id, keyword, tfidf_score) VALUES (?, ?, ?)",
                        (note["id"], keyword, round(score, 6))
                    )
        except Exception as e:
            raise RuntimeError(f"更新搜索索引失败: {e}")
