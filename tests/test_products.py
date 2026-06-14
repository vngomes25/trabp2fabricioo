def test_root(client):
    response = client.get("/")
    assert response.status_code == 200


def test_create_product(client):
    response = client.post("/products/", json={
        "name": "Notebook",
        "description": "Notebook gamer",
        "price": 3500.00,
        "stock": 10,
    })
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Notebook"
    assert data["price"] == 3500.00
    assert data["stock"] == 10
    assert data["id"] is not None
    assert "created_at" in data


def test_create_product_sem_descricao(client):
    response = client.post("/products/", json={"name": "Mouse", "price": 50.0})
    assert response.status_code == 201
    assert response.json()["description"] is None


def test_create_product_preco_invalido(client):
    response = client.post("/products/", json={"name": "Produto", "price": -10.0, "stock": 5})
    assert response.status_code == 422


def test_create_product_sem_nome(client):
    response = client.post("/products/", json={"price": 100.0})
    assert response.status_code == 422


def test_list_products_vazio(client):
    response = client.get("/products/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_products(client):
    client.post("/products/", json={"name": "Produto A", "price": 100.0, "stock": 5})
    client.post("/products/", json={"name": "Produto B", "price": 200.0, "stock": 3})

    response = client.get("/products/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Produto A"
    assert data[1]["name"] == "Produto B"


def test_get_product(client):
    create = client.post("/products/", json={"name": "Teclado", "price": 150.0, "stock": 8})
    product_id = create.json()["id"]

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Teclado"
    assert data["price"] == 150.0
    assert data["id"] == product_id


def test_get_product_nao_encontrado(client):
    response = client.get("/products/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"


def test_update_product(client):
    create = client.post("/products/", json={"name": "Monitor", "price": 800.0, "stock": 3})
    product_id = create.json()["id"]

    response = client.put(f"/products/{product_id}", json={"price": 750.0, "stock": 5})
    assert response.status_code == 200
    data = response.json()
    assert data["price"] == 750.0
    assert data["stock"] == 5
    assert data["name"] == "Monitor"


def test_update_product_nome(client):
    create = client.post("/products/", json={"name": "Produto Antigo", "price": 50.0})
    product_id = create.json()["id"]

    response = client.put(f"/products/{product_id}", json={"name": "Produto Novo"})
    assert response.status_code == 200
    assert response.json()["name"] == "Produto Novo"


def test_update_product_nao_encontrado(client):
    response = client.put("/products/9999", json={"price": 10.0})
    assert response.status_code == 404


def test_delete_product(client):
    create = client.post("/products/", json={"name": "Headset", "price": 300.0, "stock": 6})
    product_id = create.json()["id"]

    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 204

    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 404


def test_delete_product_nao_encontrado(client):
    response = client.delete("/products/9999")
    assert response.status_code == 404
