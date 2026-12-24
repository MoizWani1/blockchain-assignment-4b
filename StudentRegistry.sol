// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract StudentRegistry {
    struct Student {
        uint id;
        string name;
        uint age;
        string department;
    }

    mapping(uint => Student) private students;
    mapping(uint => bool) private exists;

    function addStudent(
        uint id, string calldata name, uint age, string calldata department
    ) external {
        require(!exists[id], "Student already exists");
        students[id] = Student(id, name, age, department);
        exists[id] = true;
    }

    function updateStudent(
        uint id, string calldata name, uint age, string calldata department
    ) external {
        require(exists[id], "Student does not exist");
        students[id] = Student(id, name, age, department);
    }

    function getStudent(uint id) external view returns (Student memory) {
        require(exists[id], "Student does not exist");
        return students[id];
    }
}
