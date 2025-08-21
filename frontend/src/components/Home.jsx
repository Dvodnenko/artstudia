import { useEffect, useState } from "react"

// import API_KEY from '../config'
import api from "../api"
import HomePaintingCard from "./elements/HomeCards/HomePaintingCard"
import HomePerfumeCard from "./elements/HomeCards/HomePerfumeCard"
import HomeProductCard from "./elements/HomeCards/HomeProductCard"
import ProductModal from "./ProductModal"

import CartItemTest from '../components/elements/CartItemTest/CartItemTest'


function Home() {
    const [selectedProduct, setSelectedProduct] = useState(null);
    const [selectedProductType, setSelectedProductType] = useState(null);
    const [selectedProductImageUrl, setSelectedProductImageUrl] = useState(null);

    const [paintings, setPaintings] = useState([])
    const [perfumes, setPerfumes] = useState([])
    const [products, setProducts] = useState([])

    const [loading, setLoading] = useState(false)

    // the function below is used to do three actions at one moment: 
    // 1. set selected product
    // 2. set its type (painting/perfume/product)
    // 3. allow/prohibit page scrolling
    //
    // all this is used when user open/close the modal window with 
    // a product information
    //
    // this approach is more confortable, since we need to call it
    // in our components, it it wouldn't be that comfortable to do
    // all this in each place we need to

    function setSelectedProduct_(product, type, allowScroll, imgUrl){
        setSelectedProduct(product);
        setSelectedProductType(type);
        setAvailableScroll(allowScroll);
        setSelectedProductImageUrl(imgUrl);

        if (allowScroll === false) {
            // prohibit to scroll the page (the modal window is closed)
            document.body.style.overflow = 'hidden'
        } else {
            // allow to scroll the page (the modal window is opened)
            document.body.style.overflow = 'auto'
        }
    }

    useEffect(() => {
        const getPaintings = async () => {
            const data = await api.get('/paintings/get_all')
                .then((response) => {
                    setPaintings(response.data)
                })
            setLoading(false);
        };

        const getPerfumes = async () => {
            const data = await api.get('/perfumes/get_all')
                .then((response) => {
                    setPerfumes(response.data)
                })
            setLoading(false);
        };

        const getProducts = async () => {
            const data = await api.get('/products/get_all')
                .then((response) => {
                    setProducts(response.data)
                })
            setLoading(false);
        };

        getPaintings();
        getPerfumes();
        getProducts();
    }, []);

    if (loading) return <div>Loading...</div>;

    return (
        <>
<<<<<<< HEAD
            <Header />

=======
>>>>>>> cf2e119 (refactor(styles): change frontend styles)
            <main>
                {paintings.length == 0 ? <></> : 
                    <>
                        <div className=""><h2>Paintings</h2></div>
                        <section>
                                {paintings.map((element, index) => (
                                    <>
                                        <HomePaintingCard item={element} onClick={setSelectedProduct_} key={index}/>
                                    </>
                                ))}
                        </section>
                    </>
                }

                {perfumes.length == 0 ? <></> : 
                    <>
                        <div className=""><h2>Perfumes</h2></div>
                        <section>
                                {perfumes.map((element, index) => (
                                    <>
                                        <HomePerfumeCard item={element} onClick={setSelectedProduct_} key={index}/>
                                    </>
                                ))}
                        </section>
                    </>
                }

                {products.length == 0 ? <></> : 
                    <>
                        <div className=""><h2>Products</h2></div>
                        <section>
                                {products.map((element, index) => (
                                    <>
                                        <HomeProductCard item={element} onClick={setSelectedProduct_} key={index}/>
                                    </>
                                ))}
                        </section>
                    </>
                }

                <ProductModal 
                    product={selectedProduct} 
                    onClose={() => {
                        setSelectedProduct_(null, null, true);
                    }}
                    type={selectedProductType} 
                    imgUrl={selectedProductImageUrl} />
            </main>

            
            {/* <CartItemTest /> */}

        </>
    )
}


export default Home
