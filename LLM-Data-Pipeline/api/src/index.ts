import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import { PineconeClient } from '@pinecone-database/pinecone';
import OpenAI from 'openai';

dotenv.config();

const app = express();
app.use(cors());
app.use(express.json());

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

app.post('/api/query', async (req, res) => {
    try {
        const { question } = req.body;
        
        // 1. Generate query embedding
        const embeddingRes = await openai.embeddings.create({
            model: "text-embedding-ada-002",
            input: question
        });
        const queryVector = embeddingRes.data[0].embedding;
        
        // 2. Query Pinecone
        const pinecone = new PineconeClient();
        await pinecone.init({ environment: process.env.PINECONE_ENV!, apiKey: process.env.PINECONE_API_KEY! });
        const index = pinecone.Index(process.env.PINECONE_INDEX!);
        
        const queryResponse = await index.query({
            queryRequest: {
                vector: queryVector,
                topK: 3,
                includeMetadata: true
            }
        });
        
        // 3. Generate response using context
        const context = queryResponse.matches?.map(m => m.metadata?.text).join('\n\n') || "";
        const cc = await openai.chat.completions.create({
            model: "gpt-4",
            messages: [
                { role: "system", content: "You are a helpful customer support bot. Use the provided context to answer the question." },
                { role: "user", content: `Context:\n${context}\n\nQuestion:\n${question}` }
            ]
        });
        
        res.json({ answer: cc.choices[0].message.content, context_sources: queryResponse.matches });
    } catch (error) {
        console.error(error);
        res.status(500).json({ error: "Internal Server Error" });
    }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
