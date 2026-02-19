from django.shortcuts import render
from .models import Document
from .vector_store import index
from .vector_store import search
from .llm import generate_answer

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .embeddings import generate_embedding
from .vector_store import add_vector
from .utils import chunk_text

@api_view(['POST'])
def ingest(request):
    content=request.data.get('content')
    source_type=request.data.get('source_type')

    if not content:
        return Response({"error":"content requried"},status=400)
    
    Document.objects.create(
        content=content,
        source_type=source_type,
    )

    chunks=chunk_text(content)

    for chunk in chunks:
        vector=generate_embedding(chunk)
        add_vector(vector,chunk)
        
    return Response({"message":"sucessfully"})


@api_view(['POST'])
def query(request):
    

    question = request.data.get("question")

    if not question:
        return Response({"error": "Question required"}, status=400)

    query_vector = generate_embedding(question)
    top_chunks = search(query_vector, k=3)

    if not top_chunks:
        return Response({
            "answer": "No data available. Please ingest content first.",
            "sources": []
        })

    context = "\n".join(top_chunks)
    answer = generate_answer(context, question)
    
    print("Total vectors:", index.ntotal)

    return Response({
        "answer": answer,
        "sources": top_chunks
    })
