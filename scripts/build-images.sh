echo "Building empl-cre..."
cd empl_cre
docker build -t empl-cre:latest .
cd ..

echo "Building empl-del..."
cd empl_del
docker build -t empl-del:latest .
cd ..

echo "Building empl-upd..."
cd empl_upd
docker build -t empl-upd:latest .
cd ..

echo "Building empl-get..."
cd empl_get
docker build -t empl-get:latest .
cd ..

echo "All images built successfully!"

