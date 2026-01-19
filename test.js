// console.log("hi")
// console.log("Hello JavaScript");
// var a = 10;
// console.log(a);
// let age = 20;
// console.log(age);
// age = 25;
// let aaa="ppppp"
// a=18
// var a=15
// // let age=67
// const pi = 3.14;
// console.log(pi);
// console.log(age);
// console.log(a);

// // console.log(typeof )
// let name = "Prashant";
// let age = 22;
// console.log(name, age);
// console.log(typeof name);
// console.log(typeof age);



// for(let i=1; i<=5; i++){
//   console.log(i);
// }

// let i = 1;
// while(i<=5){
//   console.log(i);
//   i++;
// }

// let i = 1;
// do{
//   console.log(i);
//   i++;
// }while(i<=5);

// let arr = [10,20,30];
// for(let x of arr){
//   console.log(x);
// }

// let obj = {a:1, b:2};
// for(let key in obj){
//   console.log(key, obj[key]);
// }

// let numbers = [10, 20, 30, 40];

// numbers.forEach(function(num){
//   console.log(num);
// });

// function add(a, b){
//   return a + b;
// }

// console.log(add(5, 3));


// const multiply = function(a, b){
//   return a * b;
// }

// console.log(multiply(4, 2)); // 8

// const add = (a, b) => {
//   return a + b;
// };

// // console.log(add(5, 3)); // 8

// function greet(name="Guest"){
//   console.log("Hello", name);
// }
// greet();
// greet("Prashant");


// function sum(...nums){
//   let total = 0;
//   for(let n of nums){
//     total += n;
//   }
//   return total;
// }
// // console.log(sum(1,2,3,4));

// let arr = [10,20,30,40];
// console.log(arr[0]);
// arr.push(50);    // end add
// // arr.pop();       // end remove

// arr.unshift(5);  // start add
// arr.shift();     // start remove

// console.log(arr)

// let user = {
//   name: "Prashant",
//   age: 22,
//   city: "Bhopal"
// };

// console.log(user.name);
// // console.log(user["age"]);


// const arr = [2, 5, 8, 3, 10];
// // const result = arr.map(x => x * 2);
// // console.log(result);
// // // [4, 10, 16, 6, 20]

// const result = arr.filter(x => x > 5);
// console.log(result);
// // [8, 10]

// const marks = [40, 55, 80, 90];

// const passed = marks.filter(m => m >= 50);
// const doubled = marks.map(m => m * 2);
// const total = marks.reduce((a,b)=>a+b,0);
// console.log(passed)
// console.log(doubled)
// console.log(total)


// const user = {
//   name: "Ram",
//   age: 20,
//   city: "Bhopal"
// };

//   // Ram
// user.age    // 20
// console.log(user.name )


function counter(){
 let count = 0;
 return function(){
   count++;
   console.log(count);
 }
}

const c = counter();
c(); //1
c(); //2

