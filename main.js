class Car {
    constructor(name, year) {
        this.name = name;
        this.year = year;
    };

    age() {
        let date = new Date();
        return date.getFullYear() - this.year;
    };
}


let myCar = new Car("FORD", 2016);

console.log(myCar.age());


let num = 0;

while (num <= 10) {
    console.log(num);
    num++
};

for (let i = 0; i <= 10; i++) {
    document.getElementById("demo").innerHTML += i + "<br>";
};

let name = "OMAR"

for (let char of name) {
    document.getElementById("demo").innerHTML += name
}