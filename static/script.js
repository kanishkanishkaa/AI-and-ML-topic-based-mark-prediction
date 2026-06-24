function showPage(pageId){

    document.querySelectorAll(".page").forEach(page => {
        page.classList.remove("active-page");
    });

    document.getElementById(pageId)
            .classList.add("active-page");

    document.querySelectorAll(".sidebar ul li")
            .forEach(item => {
                item.classList.remove("active");
            });

    document.querySelectorAll(".sidebar ul li")
            .forEach(item => {

        if(item.dataset.page === pageId){
            item.classList.add("active");
        }

    });

}


window.onload = function(){

    if(document.querySelector(".result-box")){

        showPage("results");

    }

    const dataElement =
        document.getElementById("chart-data");

    if(dataElement){

        const topicData =
            JSON.parse(dataElement.textContent);

        const labels = Object.keys(topicData);
        const values = Object.values(topicData);

        const canvas =
            document.getElementById("myChart");

        if(canvas && labels.length > 0){

            const ctx = canvas.getContext("2d");

            new Chart(ctx, {

                type: "pie",

                data: {

                    labels: labels,

                    datasets: [{
                        data: values
                    }]
                }

            });

        }

    }

}

